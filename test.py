import java.util.HashMap;
import java.util.Map;
import java.util.Scanner;

// 用户注册 + 登录功能（纯Java，无数据库，内存版）
public class LoginRegisterDemo {

    // 模拟数据库：存储用户名 & 密码
    private static Map<String, String> userMap = new HashMap<>();

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        while (true) {
            System.out.println("====== Java 登录注册系统 ======");
            System.out.println("1. 注册");
            System.out.println("2. 登录");
            System.out.println("3. 退出");
            System.out.print("请选择功能：");
            String choose = sc.next();

            switch (choose) {
                case "1":
                    register(sc);
                    break;
                case "2":
                    login(sc);
                    break;
                case "3":
                    System.out.println("退出成功！");
                    return;
                default:
                    System.out.println("输入错误，请重新选择！");
            }
            System.out.println("----------------------------\n");
        }
    }

    // 注册功能
    public static void register(Scanner sc) {
        System.out.print("请输入用户名：");
        String username = sc.next();

        // 判断是否已存在
        if (userMap.containsKey(username)) {
            System.out.println("注册失败：用户名已存在！");
            return;
        }

        System.out.print("请输入密码：");
        String password = sc.next();

        // 存入内存
        userMap.put(username, password);
        System.out.println("注册成功！");
    }

    // 登录功能
    public static void login(Scanner sc) {
        System.out.print("请输入用户名：");
        String username = sc.next();

        System.out.print("请输入密码：");
        String password = sc.next();

        // 校验
        if (!userMap.containsKey(username)) {
            System.out.println("登录失败：用户不存在！");
        } else if (!userMap.get(username).equals(password)) {
            System.out.println("登录失败：密码错误！");
        } else {
            System.out.println("登录成功！欢迎你，" + username);
        }
    }
}
