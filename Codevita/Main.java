import java.io.*;
import java.util.*;

public class Main {
    static class Robot {
        String name, moves;
        char team;
        int r, c, dir, str = 0;
        boolean alive = true;
        int sr = -1, sc = -1, sdir = -1, sstr = 0;
    }

    static int dirIdx(String s) {
        s = s.toLowerCase();
        if (s.equals("north")) return 0;
        if (s.equals("east")) return 1;
        if (s.equals("south")) return 2;
        return 3;
    }

    public static void main(String[] args) throws Exception {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
        List<String> lines = new ArrayList<>();
        String line;
        while ((line = br.readLine()) != null) {
            if (!line.trim().isEmpty()) lines.add(line.trim());
        }
        if (lines.isEmpty()) return;

        int idx = 0;
        String[] rc = lines.get(idx++).split("\\s+");
        int R = Integer.parseInt(rc[0]), C = Integer.parseInt(rc[1]);

        String[][] grid = new String[R][C];
        boolean[][] isCp = new boolean[R][C];
        for (int r = 0; r < R; r++) {
            String[] row = lines.get(idx++).split("\\s+");
            for (int c = 0; c < C; c++) {
                grid[r][c] = row[c];
                if (row[c].length() > 1 && row[c].charAt(0) == 'c' && Character.isDigit(row[c].charAt(1))) {
                    isCp[r][c] = true;
                }
            }
        }

        String[] names = lines.get(idx++).split("\\s+");
        String[] movesArr = lines.get(idx++).split("\\s+");
        int N = names.length;

        Map<String, Robot> map = new HashMap<>();
        List<Robot> robots = new ArrayList<>();
        for (int i = 0; i < N; i++) {
            String[] p = lines.get(idx++).split("\\s+");
            Robot rb = new Robot();
            rb.name = p[0];
            rb.team = p[0].charAt(0);
            rb.dir = dirIdx(p[1]);
            for (int j = 0; j < N; j++) {
                if (names[j].equals(rb.name)) rb.moves = movesArr[j];
            }
            for (int r = 0; r < R; r++) {
                for (int c = 0; c < C; c++) {
                    if (grid[r][c].equals(rb.name)) {
                        rb.r = r;
                        rb.c = c;
                        grid[r][c] = ".";
                    }
                }
            }
            map.put(rb.name, rb);
            robots.add(rb);
        }

        int[] dr = {-1, 0, 1, 0}, dc = {0, 1, 0, -1};
        boolean[][] collected = new boolean[R][C];
        int L = robots.get(0).moves.length();

        for (int step = 0; step < L; step++) {
            for (Robot rb : robots) {
                if (!rb.alive) continue;
                char cmd = rb.moves.charAt(step);
                if (cmd == 'L') rb.dir = (rb.dir + 3) % 4;
                else if (cmd == 'R') rb.dir = (rb.dir + 1) % 4;
                int nr = rb.r + dr[rb.dir], nc = rb.c + dc[rb.dir];
                if (nr >= 0 && nr < R && nc >= 0 && nc < C && !grid[nr][nc].equals("#")) {
                    rb.r = nr;
                    rb.c = nc;
                }
            }

            boolean[][] newCp = new boolean[R][C];
            for (Robot rb : robots) {
                if (rb.alive && isCp[rb.r][rb.c] && !collected[rb.r][rb.c]) {
                    rb.str += 10;
                    rb.sr = rb.r; rb.sc = rb.c; rb.sdir = rb.dir; rb.sstr = rb.str;
                    newCp[rb.r][rb.c] = true;
                }
            }
            for (int r = 0; r < R; r++)
                for (int c = 0; c < C; c++)
                    if (newCp[r][c]) collected[r][c] = true;

            List<Robot>[][] cell = new ArrayList[R][C];
            for (Robot rb : robots) {
                if (rb.alive) {
                    if (cell[rb.r][rb.c] == null) cell[rb.r][rb.c] = new ArrayList<>();
                    cell[rb.r][rb.c].add(rb);
                }
            }

            Set<Robot> dead = new HashSet<>();
            Map<Robot, Integer> gain = new HashMap<>();

            for (int r = 0; r < R; r++) {
                for (int c = 0; c < C; c++) {
                    if (cell[r][c] != null && cell[r][c].size() >= 2) {
                        Robot a = cell[r][c].get(0), b = cell[r][c].get(1);
                        if (a.team != b.team) {
                            if (a.str > b.str) { dead.add(b); gain.put(a, 5); }
                            else if (b.str > a.str) { dead.add(a); gain.put(b, 5); }
                            else { dead.add(a); dead.add(b); }
                        }
                    }
                }
            }

            Map<Robot, Robot> target = new HashMap<>();
            for (Robot s : robots) {
                if (!s.alive || dead.contains(s)) continue;
                int nr = s.r + dr[s.dir], nc = s.c + dc[s.dir];
                while (nr >= 0 && nr < R && nc >= 0 && nc < C && !grid[nr][nc].equals("#")) {
                    if (cell[nr][nc] != null) {
                        Robot hit = null;
                        for (Robot x : cell[nr][nc]) if (x != s) { hit = x; break; }
                        if (hit != null) {
                            if (hit.team != s.team) target.put(s, hit);
                            break;
                        }
                    }
                    nr += dr[s.dir];
                    nc += dc[s.dir];
                }
            }

            Set<Robot> paired = new HashSet<>();
            for (Map.Entry<Robot, Robot> e : target.entrySet()) {
                Robot a = e.getKey(), b = e.getValue();
                if (target.get(b) == a && !paired.contains(a)) {
                    paired.add(a); paired.add(b);
                    if (a.str > b.str) { dead.add(b); gain.put(a, 5); }
                    else if (b.str > a.str) { dead.add(a); gain.put(b, 5); }
                    else { dead.add(a); dead.add(b); }
                }
            }

            for (Map.Entry<Robot, Robot> e : target.entrySet()) {
                Robot s = e.getKey(), t = e.getValue();
                if (dead.contains(s) || dead.contains(t)) continue;
                if (t.dir != (s.dir + 2) % 4) {
                    dead.add(t);
                    gain.put(s, 5);
                }
            }

            for (Robot rb : robots) {
                if (rb.alive && !dead.contains(rb)) rb.str += gain.getOrDefault(rb, 0);
            }

            for (Robot rb : dead) {
                if (rb.sr != -1) {
                    rb.r = rb.sr; rb.c = rb.sc; rb.dir = rb.sdir; rb.str = rb.sstr;
                } else {
                    rb.alive = false;
                }
            }
        }

        robots.sort(Comparator.comparing(a -> a.name));
        boolean any = false;
        for (Robot rb : robots) {
            if (rb.alive) {
                System.out.println(rb.name + " " + rb.str);
                any = true;
            }
        }
        if (!any) System.out.println(0);
    }
}