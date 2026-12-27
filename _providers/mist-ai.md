---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 520
  human_in_the_loop: 15
  name: Juniper Mist AI Agentic Access
  operation_count: 1037
  slug: mist-ai-agentic-access
  summary_line: 1037 operations · 520 acting · 15 human-in-the-loop
api_count: 2
apis:
- description: Mist exposes a WebSocket channel for real-time event subscriptions including device events, location updates, presence, RSSI, stats, and Marvis events. Clients authenticate with an API token and subsc
  name: Juniper Mist WebSocket Streaming API
  slug: juniper-mist-websocket-streaming
- description: Mist Webhooks deliver outbound HTTP POST notifications for events at the Organization or Site scope. Supported topics include audits, alarms, device events, client join/disconnect/sessions, Zone enter
  name: Juniper Mist Webhooks API
  slug: juniper-mist-webhooks
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: 'Admin API calls can be used to create, manage or authenticate Mist administrators. To register administrators into an existing MSP account or Organization, please check: * [Invite Msp Admin](/#operati'
  name: Juniper Mist AI Admins API
  slug: mist-ai-admins-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'Login Endpoints when using Login/Password authentication, with or without 2FA. If the Login/Password authentication is successful, Mist will add a `csrftoken` cookie that must be added into the later '
  name: Juniper Mist AI Admins Login API
  slug: mist-ai-admins-login-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'A Mist account can be linked to OAuth2 providers: 1. First, login with your Mist account 2. Obtain the Authorization URL for Linking with [Get Oauth 2 Authorization Url for Login](/#operations/getOaut'
  name: Juniper Mist AI Admins Login - OAuth2 API
  slug: mist-ai-admins-login-oauth2-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Logout Endpoints when using Login/Password authentication, with or without 2FA.
  name: Juniper Mist AI Admins Logout API
  slug: mist-ai-admins-logout-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Admin Lookup API Call is mainly used by Web UIs to know if a user must be redirected to an SSO URL for login.
  name: Juniper Mist AI Admins Lookup API
  slug: mist-ai-admins-lookup-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Endpoints used to trigger a password recovery and validate the token sent by email.
  name: Juniper Mist AI Admins Recover Password API
  slug: mist-ai-admins-recover-password-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: API Calls to retrieve constant values that can be used in different parts of the configuration
  name: Juniper Mist AI Constants Definitions API
  slug: mist-ai-constants-definitions-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: API Calls to retrieve the definitions of the Mist events. These definitions are providing example of the Webhook payloads
  name: Juniper Mist AI Constants Events API
  slug: mist-ai-constants-events-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: API Calls to retrieve the list of Hardware Models and their features
  name: Juniper Mist AI Constants Models API
  slug: mist-ai-constants-models-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: In a typical enterprise, a separate group of people, Installers, are responsible for install new devices. May it be a new installation (e.g. new stores), a replacement installation (e.g. replacing Cis
  name: Juniper Mist AI Installer API
  slug: mist-ai-installer-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An MSP Admin refers to a user who has access to the Juniper Mist managed service provider (MSP) portal and is responsible for managing and administering the network operations of multiple customer org
  name: Juniper Mist AI MSPs Admins API
  slug: mist-ai-msps-admins-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: MSP (Managed Service Provider) contains multiple Organizations.
  name: Juniper Mist AI MSPs API
  slug: mist-ai-msps-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to locate a device across all the Organizations attached to the MSP account.
  name: Juniper Mist AI MSPs Inventory API
  slug: mist-ai-msps-inventory-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Licenses are a type of service or access that customers can purchase for various features or services offered by a company. Subscriptions can have different statuses, such as active, expired, exceeded
  name: Juniper Mist AI MSPs Licenses API
  slug: mist-ai-msps-licenses-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Manage the Mist portal logo at the MSP level. This logo will be displayed instead of the Juniper Mist Logo for all the Organizations attached to this MSP account.
  name: Juniper Mist AI MSPs Logo API
  slug: mist-ai-msps-logo-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Audit Logs are records of activities initiated by users, providing a history of actions such as accessing, creating, updating, or deleting resources or components at the MSP level. These logs allow su
  name: Juniper Mist AI MSPs Logs API
  slug: mist-ai-msps-logs-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Marvis is an AI-driven, interactive virtual network assistant that streamlines network operations, simplifies troubleshooting, and provides an enhanced user experience. It offers real-time network vis
  name: Juniper Mist AI MSPs Marvis API
  slug: mist-ai-msps-marvis-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Org Groups a way to group Organizations together based on certain criteria. They can be used for easier management and organization of multiple organizations within the MSP portal.
  name: Juniper Mist AI MSPs Org Groups API
  slug: mist-ai-msps-org-groups-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An organization usually represents a customer - which has inventories, licenses. An Organization can contain multiple sites. A site usually represents a deployment at the same location (a campus, an o
  name: Juniper Mist AI MSPs Orgs API
  slug: mist-ai-msps-orgs-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: SLEs, or Service-Level Expectations, are metrics used to monitor and report on the user experience of a Wireless, Wired or Wan network. They are generated through data science and machine learning alg
  name: Juniper Mist AI MSPs SLEs API
  slug: mist-ai-msps-sles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: MSP SSO, or Single Sign-On, is a method of authentication that allows users to securely log in to multiple applications and websites with a single set of login credentials. It involves integrating the
  name: Juniper Mist AI MSPs SSO API
  slug: mist-ai-msps-sso-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: MSP SSO roles refer to the different functions assigned to users within a Single Sign-On (SSO) system. These roles determine the tasks and actions that users can perform within the SSO system. There a
  name: Juniper Mist AI MSPs SSO Roles API
  slug: mist-ai-msps-sso-roles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Support tickets are a means for users to seek assistance and resolve issues they encounter with a product or service. They allow users to communicate their problems or questions to the Juniper Mist su
  name: Juniper Mist AI MSPs Tickets API
  slug: mist-ai-msps-tickets-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'An org admin, or organization administrator, is a user with administrative privileges within a specific organization. They have the authority to manage and oversee the operations and settings of that '
  name: Juniper Mist AI Orgs Admins API
  slug: mist-ai-orgs-admins-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The "Advanced Anti-Malware" feature in Sky ATP is a comprehensive security solution that leverages multiple techniques to detect and prevent malware attacks. Here are the key components of this featur
  name: Juniper Mist AI Orgs Advanced Anti Malware Profiles API
  slug: mist-ai-orgs-advanced-anti-malware-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An Alarm Template is a set of Alarm Rules that could be applied to one or more sites (while each site can only pick one Alarm Template), or to the whole org. Once created, the Alarm template must be a
  name: Juniper Mist AI Orgs Alarm Templates API
  slug: mist-ai-orgs-alarm-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Alarms are triggered based on certain events. Alarms could be configured using an Alarm Template.
  name: Juniper Mist AI Orgs Alarms API
  slug: mist-ai-orgs-alarms-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'Antivirus profiles are used to define the content to scan for any malware and the action to be taken when malware is detected. These profiles can be assigned to Content Security policies to scan Web, '
  name: Juniper Mist AI Orgs Antivirus Profiles API
  slug: mist-ai-orgs-antivirus-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: AP Templates are defining Wi-Fi and AP settings that can be assigned to Access Points based on different types of rules. AP Templates must be assigned to one or multiple sites to be used.
  name: Juniper Mist AI Orgs AP Templates API
  slug: mist-ai-orgs-ap-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An organization usually represents a customer - which has inventories, licenses. An Organization can contain multiple sites. A site usually represents a deployment at the same location (a campus, an o
  name: Juniper Mist AI Orgs API
  slug: mist-ai-orgs-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Org API token is a unique identifier used by an application to authenticate and access a service's API. These tokens are used to authenticate requests made to the API server and ensure secure access t
  name: Juniper Mist AI Orgs API Tokens API
  slug: mist-ai-orgs-api-tokens-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An Asset Filter is a feature that allows users to define specific criteria or conditions to filter and display only certain assets based on their attributes or properties. This requires the Asset Visi
  name: Juniper Mist AI Orgs Asset Filters API
  slug: mist-ai-orgs-asset-filters-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An Asset refers to any equipment or item that is being tracked and monitored using Bluetooth Low Energy (BLE) beacon tags. This requires the Asset Visibility subscription.
  name: Juniper Mist AI Orgs Assets API
  slug: mist-ai-orgs-assets-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to manage Organization Certificates. The certificates can be used bu Access Assurance, during the SSO/SAML Authentication, ...
  name: Juniper Mist AI Orgs Cert API
  slug: mist-ai-orgs-cert-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Marvis Invites can be generated for (and belongs to) an Org. They can be generated by an Admin of an Org and can be revoked at anytime. Marvis Clients are devices that have the Marvis Android Client i
  name: Juniper Mist AI Orgs Clients - Marvis API
  slug: mist-ai-orgs-clients-marvis-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: NAC Clients are devices connected to the network and authenticated by Juniper Mist Access Assurance.
  name: Juniper Mist AI Orgs Clients - NAC API
  slug: mist-ai-orgs-clients-nac-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: SDK Clients are devices that have installed an application using the Mist Software Development Kit (SDK). These clients can provide specific data and information that is not available without the inst
  name: Juniper Mist AI Orgs Clients - SDK API
  slug: mist-ai-orgs-clients-sdk-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: WAN Clients are devices connected to a Juniper SRX or SSX gateway monitor or managed by Mist
  name: Juniper Mist AI Orgs Clients - Wan API
  slug: mist-ai-orgs-clients-wan-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Wired Clients are Wired devices connected to a Juniper switch monitored or managed by Mist.
  name: Juniper Mist AI Orgs Clients - Wired API
  slug: mist-ai-orgs-clients-wired-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Wireless Clients are Wi-Fi devices connected to a Juniper Mist Access Point.
  name: Juniper Mist AI Orgs Clients - Wireless API
  slug: mist-ai-orgs-clients-wireless-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: CRLs, or Certificate Revocation Lists, are time-stamped lists that identify digital certificates that have been invalidated before their expiration date. They include information about the reasons for
  name: Juniper Mist AI Orgs CRL API
  slug: mist-ai-orgs-crl-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'While Templates / RF Templates / Network Templates / Gateway Templates provides powerful ways to control how a Device\''s configuration is derived for a Site. There are cases where you\''d like another '
  name: Juniper Mist AI Orgs Device Profiles API
  slug: mist-ai-orgs-device-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls specific to AOS (Aruba Operating System) devices
  name: Juniper Mist AI Orgs Devices - AOS API
  slug: mist-ai-orgs-devices-aos-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Devices are any Network device managed or monitored by Juniper Mist. It can be * Wireless Access Points * Juniper Switch (EX, QFX) * Juniper WAN Gateway (SRX, SSR) * Mist Edges * Other or 3rd party de
  name: Juniper Mist AI Orgs Devices API
  slug: mist-ai-orgs-devices-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Call for 3rd party devices
  name: Juniper Mist AI Orgs Devices - Others API
  slug: mist-ai-orgs-devices-others-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls specific to SSR devices
  name: Juniper Mist AI Orgs Devices - SSR API
  slug: mist-ai-orgs-devices-ssr-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Orgs Events are all the system level changes at the org level
  name: Juniper Mist AI Orgs Events API
  slug: mist-ai-orgs-events-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: EVPN allows an alternative but more efficient LAN architecture utilizing VxLAN / MP-BGP - separating control plane (MAC / IP Learning) from forwarding plane. In our implementation, following the steps
  name: Juniper Mist AI Orgs EVPN Topologies API
  slug: mist-ai-orgs-evpn-topologies-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Gateway Template is applied to a site for gateway(s) in a site. When Templates are not used, Site Setting holds settings for multiple device types and they can differ to set device_type specific confi
  name: Juniper Mist AI Orgs Gateway Templates API
  slug: mist-ai-orgs-gateway-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Guests are users who are accessing the wi-fi network as a temporary or non-permanent visitor.
  name: Juniper Mist AI Orgs Guests API
  slug: mist-ai-orgs-guests-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An IDP profile is a set of predefined rules and actions that determine how the Intrusion Detection and Prevention (IDP) system handles network traffic. It allows you to selectively enforce attack dete
  name: Juniper Mist AI Orgs IDP Profiles API
  slug: mist-ai-orgs-idp-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The integration between Mist and Cradlepoint allows users to utilize Cradlepoint 5G cellular adapters with Juniper's wired, wireless, and SD-WAN solutions driven by Mist AI. With this integration, use
  name: Juniper Mist AI Orgs Integration Cradlepoint API
  slug: mist-ai-orgs-integration-cradlepoint-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'JSE stands for Juniper Secure Edge and it is a feature within the Mist UI that allows customers to configure Secure Cloud Connectors. With JSE, users can establish a tunnel via IPSEC protocol and use '
  name: Juniper Mist AI Orgs Integration JSE API
  slug: mist-ai-orgs-integration-jse-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Juniper Integration can be used to synchronize Juniper Support Insights (JSI) information.
  name: Juniper Mist AI Orgs Integration Juniper API
  slug: mist-ai-orgs-integration-juniper-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Sky Advanced Threat Prevention (Sky ATP) is a cloud-based security designed to detect and mitigate advanced threats in real-time, ensuring the security and integrity of your network. The integration o
  name: Juniper Mist AI Orgs Integration SkyATP API
  slug: mist-ai-orgs-integration-skyatp-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'In Zscaler UI: 1. add Partner Integration at https://admin.zscalerbeta.net/#administration/partner-integration 2. Add Partner Administrator Role at https://admin.zscalerbeta.net/#administration/role-m'
  name: Juniper Mist AI Orgs Integration Zscaler API
  slug: mist-ai-orgs-integration-zscaler-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Org Inventory allows administrators to view and manage all devices registered (claimed) to the Organization.
  name: Juniper Mist AI Orgs Inventory API
  slug: mist-ai-orgs-inventory-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Juniper Support Insight is a free service provided to all Mist customers. You can adopt your devices via a few lines CLI commands. Allowing you to * get some basic information about the adopted device
  name: Juniper Mist AI Orgs JSI API
  slug: mist-ai-orgs-jsi-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Licenses are a type of service or access that customers can purchase for various features or services offered by a company. Subscriptions can have different statuses, such as active, expired, exceeded
  name: Juniper Mist AI Orgs Licenses API
  slug: mist-ai-orgs-licenses-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Linked Application are Third party applications linked to the Mist Organization. This is usually using OAuth2.0 or API integrations for a Cloud-to-Cloud Communication.
  name: Juniper Mist AI Orgs Linked Applications API
  slug: mist-ai-orgs-linked-applications-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Audit Logs are records of activities initiated by users, providing a history of actions such as accessing, creating, updating, or deleting resources or components at the Org level. These logs allow su
  name: Juniper Mist AI Orgs Logs API
  slug: mist-ai-orgs-logs-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: These API Calls to import Site Maps at the Org level
  name: Juniper Mist AI Orgs Maps API
  slug: mist-ai-orgs-maps-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Marvis is an AI-driven, interactive virtual network assistant that streamlines network operations, simplifies troubleshooting, and provides an enhanced user experience. It offers real-time network vis
  name: Juniper Mist AI Orgs Marvis API
  slug: mist-ai-orgs-marvis-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Marvis Clients are devices that have the Marvis Android Client installed on them and are connected to a Juniper Mist AP. They provide detailed data and telemetry about the client's wireless connection
  name: Juniper Mist AI Orgs Marvis Invites API
  slug: mist-ai-orgs-marvis-invites-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'A Mist Edge Cluster (MxCluster) is a group of Juniper Mist Edge devices that are configured to work together in order to provide high availability and load balancing for the tunneling of traffic from '
  name: Juniper Mist AI Orgs MxClusters API
  slug: mist-ai-orgs-mxclusters-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Mist Edge (MxEdge) is a physical or virtual appliance that is deployed in a network to provide centralized data path for user traffic or as a RADIUS Proxy, which was traditionally performed by legac
  name: Juniper Mist AI Orgs MxEdges API
  slug: mist-ai-orgs-mxedges-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Mist Tunnel (MxTunnel) is a configuration object that allows for the tunneling of user VLANs from the Access Points (APs) to a central point on the network. It specifies the VLAN IDs that need to be
  name: Juniper Mist AI Orgs MxTunnels API
  slug: mist-ai-orgs-mxtunnels-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: By default, Mist is automatically retrieving the PKI CRL by using the CRL Distribution Point provided by Certification Authority. In case this information is not provided, or the CRL is not publicly a
  name: Juniper Mist AI Orgs NAC CRL API
  slug: mist-ai-orgs-nac-crl-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The NAC IDP allows users to integrate with various Identity Providers (IDPs) to enhance authentication and access control. Admins can configure identity providers such as microsoft EntraID, okta workf
  name: Juniper Mist AI Orgs NAC IDP API
  slug: mist-ai-orgs-nac-idp-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: NAC Portals are for onboard Wireless and Wired client with 802.1X The NAC Portal is a web-based interface that allows users to authenticate and gain access to the network. It is typically used for gue
  name: Juniper Mist AI Orgs NAC Portals API
  slug: mist-ai-orgs-nac-portals-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The NAC Rules (or Auth Policies) are a set of rules that devices and users must fulfill in order to gain access to the network and use network resources. Juniper Mist Access Assurance evaluates authen
  name: Juniper Mist AI Orgs NAC Rules API
  slug: mist-ai-orgs-nac-rules-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: NAC Tags are the building blocks to compose nacrules. They can either appear in the "matching" / "not_matching" sections of a nacrule, in which case they play the role of classifiers, or they could ap
  name: Juniper Mist AI Orgs NAC Tags API
  slug: mist-ai-orgs-nac-tags-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Network Template is a configuration template that allows for the consistent and standardized configuration of switches across an organization's network infrastructure. It includes settings such as r
  name: Juniper Mist AI Orgs Network Templates API
  slug: mist-ai-orgs-network-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Network refers to a group or segment of users that are defined for use across the entire organization.
  name: Juniper Mist AI Orgs Networks API
  slug: mist-ai-orgs-networks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Premium Analytics is an advanced, cloud-based analytics service offered by Juniper Mist. It provides end-to-end network observability and allows users to gain unique insights into networking and locat
  name: Juniper Mist AI Orgs Premium Analytics API
  slug: mist-ai-orgs-premium-analytics-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: PSK Self-Service Portals are for 1. **Wi-Fi users** who want to connect to a WLAN with personal PSK, they're told to connect to a URL where they can login (likely through company\u2019s SSO) and get t
  name: Juniper Mist AI Orgs Psk Portals API
  slug: mist-ai-orgs-psk-portals-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A multi PSK (Pre-Shared Key) is a feature that allows the use of multiple PSKs for securing network connections. It provides a simple and comprehensive way to onboard client devices without relying on
  name: Juniper Mist AI Orgs Psks API
  slug: mist-ai-orgs-psks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to manage organization-level reports, such as E911 AP BSSID report exports.
  name: Juniper Mist AI Orgs Reports API
  slug: mist-ai-orgs-reports-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Rf Templates are a feature in Juniper Mist wireless assurance that allow for uniform radio configurations to be applied across all sites in an organization. These templates can be customized to includ
  name: Juniper Mist AI Orgs RF Templates API
  slug: mist-ai-orgs-rf-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Orgs SCEP API from Juniper Mist AI — 3 operation(s) for orgs scep.
  name: Juniper Mist AI Orgs SCEP API
  slug: mist-ai-orgs-scep-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: SDK Invites can be generated for (and belongs to) an Org. They can be generated by an Admin of an Org and can be revoked at anytime.
  name: Juniper Mist AI Orgs SDK Invites API
  slug: mist-ai-orgs-sdk-invites-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Orgs SDK Templates API from Juniper Mist AI — 2 operation(s) for orgs sdk templates.
  name: Juniper Mist AI Orgs SDK Templates API
  slug: mist-ai-orgs-sdk-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Sky ATP Secintel Profile
  name: Juniper Mist AI Orgs SecIntel Profiles API
  slug: mist-ai-orgs-secintel-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'Security Policy is designed to audit / catch discrepancies between "what''s intended to be running" versus "what''s actually running" in a network. Many big organizations have separated Security and IT '
  name: Juniper Mist AI Orgs Security Policies API
  slug: mist-ai-orgs-security-policies-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Services Policies are a security policy that defines who can access applications, they are used to control access to applications and ensure proper traffic management within a network. It determines t
  name: Juniper Mist AI Orgs Service Policies API
  slug: mist-ai-orgs-service-policies-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'A Service refers to the applications that network users will connect to. These applications represent traffic destinations and are essential for defining network policies and security configurations. '
  name: Juniper Mist AI Orgs Services API
  slug: mist-ai-orgs-services-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to manage the Mist Organization Settings
  name: Juniper Mist AI Orgs Setting API
  slug: mist-ai-orgs-setting-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Site templates are pre-configured sets of attributes and settings that can be applied to one or more sites in a Mist Organization. These templates allow for quick and consistent configuration of sites
  name: Juniper Mist AI Orgs Site Templates API
  slug: mist-ai-orgs-site-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Site groups are a group of sites under the same Org. It's many-to-many mapping to sites
  name: Juniper Mist AI Orgs Sitegroups API
  slug: mist-ai-orgs-sitegroups-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to Create or Get the Organization Sites. Use the [Site Settings](https://www.juniper.net/documentation/us/en/software/mist/api/http/api/sites/setting/overview) to configure or update the Sit
  name: Juniper Mist AI Orgs Sites API
  slug: mist-ai-orgs-sites-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Org SLEs, or Service-Level Expectations, are metrics used to monitor and report on the user experience of a Wireless, Wired or Wan network. They are generated through data science and machine learning
  name: Juniper Mist AI Orgs SLEs API
  slug: mist-ai-orgs-sles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Org SSO, or Single Sign-On, is a method of authentication that allows users to securely log in to multiple applications and websites with a single set of login credentials. It involves integrating the
  name: Juniper Mist AI Orgs SSO API
  slug: mist-ai-orgs-sso-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: SSO roles refer to the different functions assigned to users within a Single Sign-On (SSO) system. These roles determine the tasks and actions that users can perform within the SSO system. There are t
  name: Juniper Mist AI Orgs SSO Roles API
  slug: mist-ai-orgs-sso-roles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Org and related items
  name: Juniper Mist AI Orgs Stats API
  slug: mist-ai-orgs-stats-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Assets at the Org level
  name: Juniper Mist AI Orgs Stats - Assets API
  slug: mist-ai-orgs-stats-assets-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the BGP Peers (WAN Assurance)
  name: Juniper Mist AI Orgs Stats - BGP Peers API
  slug: mist-ai-orgs-stats-bgp-peers-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Managed and Monitored Devices at the Org level By default, the API call only returns a subset of the available fields. Additional fields can be requeste
  name: Juniper Mist AI Orgs Stats - Devices API
  slug: mist-ai-orgs-stats-devices-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Edges at the Org level
  name: Juniper Mist AI Orgs Stats - MxEdges API
  slug: mist-ai-orgs-stats-mxedges-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about OSPF peers at the Org level
  name: Juniper Mist AI Orgs Stats - Ospf API
  slug: mist-ai-orgs-stats-ospf-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Other/3rd party devices at the Org level
  name: Juniper Mist AI Orgs Stats - Other Devices API
  slug: mist-ai-orgs-stats-other-devices-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Wired Ports at the Org level
  name: Juniper Mist AI Orgs Stats - Ports API
  slug: mist-ai-orgs-stats-ports-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Organization Sites
  name: Juniper Mist AI Orgs Stats - Sites API
  slug: mist-ai-orgs-stats-sites-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Tunnels at the Org level
  name: Juniper Mist AI Orgs Stats - Tunnels API
  slug: mist-ai-orgs-stats-tunnels-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the VPN Peers (WAN Assurance)
  name: Juniper Mist AI Orgs Stats - VPN Peers API
  slug: mist-ai-orgs-stats-vpn-peers-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Support tickets are a means for users to seek assistance and resolve issues they encounter with a product or service. They allow users to communicate their problems or questions to the Juniper Mist su
  name: Juniper Mist AI Orgs Tickets API
  slug: mist-ai-orgs-tickets-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Org UI Settings are used to configure the MArvis dashboards
  name: Juniper Mist AI Orgs UI Settings API
  slug: mist-ai-orgs-ui-settings-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: NAC User MACs (Endpoints) provide a database of endpoints identified by their MAC addresses. They can be used assign each endpoint with various attributes, such as name, VLAN, role and client label. O
  name: Juniper Mist AI Orgs User MACs API
  slug: mist-ai-orgs-user-macs-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Vars endpoints are used to retrieve the list of Site Variables across all the Sites.
  name: Juniper Mist AI Orgs Vars API
  slug: mist-ai-orgs-vars-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: VPNs endpoints are used to create the WAN Assurance Overlay configuration between a Hub and one or multiple WAN Edge Gateways. When configuring the Hub and Spokes from the Mist UI, the UI is automatic
  name: Juniper Mist AI Orgs VPNs API
  slug: mist-ai-orgs-vpns-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An Org Webhook is a configuration that allows real-time events and data from the Org to be pushed to a provided url. It enables the collection of information about various topics such as device events
  name: Juniper Mist AI Orgs Webhooks API
  slug: mist-ai-orgs-webhooks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'A WLAN template is a collection of WLAN policies, Tunneling Policies, and WxLAN policies. It is used for creating and managing WLAN configurations at an organizational level. WLAN templates allow for '
  name: Juniper Mist AI Orgs WLAN Templates API
  slug: mist-ai-orgs-wlan-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An Org Wlan is a wireless local area network that is configured at the Org level and applied to a WLAN template. It allows for the creation and management of wireless network settings, such as SSIDs (
  name: Juniper Mist AI Orgs Wlans API
  slug: mist-ai-orgs-wlans-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: ORg WxRules are a set of rules, restrictions, and settings that can be applied to WLANs within a specific WLAN Template. These policies determine how the devices and traffic are treated by the network
  name: Juniper Mist AI Orgs WxRules API
  slug: mist-ai-orgs-wxrules-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Wxtags are tags or groups that can be created and used within the Org. They are used to classify users and resources and can be applied to Access Points, WLAN configurations or WxRules within that sit
  name: Juniper Mist AI Orgs WxTags API
  slug: mist-ai-orgs-wxtags-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A WxLan Tunnel (WxTunnel) are used to create a secure connection between Juniper Mist Access Points and third-party VPN concentrators using protocols such as L2TPv3 or dmvpn. These tunnels allow for t
  name: Juniper Mist AI Orgs WxTunnels API
  slug: mist-ai-orgs-wxtunnels-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API calls related to the currently connected user account.
  name: Juniper Mist AI Self Account API
  slug: mist-ai-self-account-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API calls related to the alarm subscriptions for the currently connected user account.
  name: Juniper Mist AI Self Alarms API
  slug: mist-ai-self-alarms-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Like many other API providers, it's also possible to generate API Tokens to be used (in HTTP Header) for authentication. An API token ties to a Admin with equal or less privileges. **Notes:** * an API
  name: Juniper Mist AI Self API Token API
  slug: mist-ai-self-api-token-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API calls related to the audit logs subscriptions for the currently connected user account.
  name: Juniper Mist AI Self Audit Logs API
  slug: mist-ai-self-audit-logs-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API calls related to Two Factor Authentication for the currently connected user account.
  name: Juniper Mist AI Self MFA API
  slug: mist-ai-self-mfa-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'A Mist account can be linked to OAuth2 providers: 1. First, login with your Mist account 2. Obtain the Authorization URL for Linking 3. Obtain the authorization code by clicking / going through Author'
  name: Juniper Mist AI Self OAuth2 API
  slug: mist-ai-self-oauth2-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Advanced Anti Malware Profiles at the site level can be used to get the site derived profiles, meaning the org level configuration with the site variables resolved..
  name: Juniper Mist AI Sites Advanced Anti Malware Profiles API
  slug: mist-ai-sites-advanced-anti-malware-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Alarms are triggered based on certain events. Alarms could be configured using an [Orgs Alarm Template]($h/Orgs%20Alarm%20Templates/_overview).
  name: Juniper Mist AI Sites Alarms API
  slug: mist-ai-sites-alarms-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Sites Anomaly API from Juniper Mist AI — 3 operation(s) for sites anomaly.
  name: Juniper Mist AI Sites Anomaly API
  slug: mist-ai-sites-anomaly-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Antivirus Profiles at the site level can be used to get the site derived profiles, meaning the org level configuration with the site variables resolved..
  name: Juniper Mist AI Sites Antivirus Profiles API
  slug: mist-ai-sites-antivirus-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: AP Templates are defining Wi-Fi and AP settings that can be assigned to Access Points based on different types of rules. Site AP Templates are created and managed at the site level and can only be ref
  name: Juniper Mist AI Sites AP Templates API
  slug: mist-ai-sites-ap-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A site represents a project, a deployment. For MSP, it can be as small as a coffee shop or a five-star 600-room hotel. A site contains a set of Maps, Wlans, Policies, Zones.
  name: Juniper Mist AI Sites API
  slug: mist-ai-sites-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Applications contains a list of applications users are interested in monitoring / routing / policing
  name: Juniper Mist AI Sites Applications API
  slug: mist-ai-sites-applications-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An Asset Filter is a feature that allows users to define specific criteria or conditions to filter and display only certain assets based on their attributes or properties. Site Asset Filters are creat
  name: Juniper Mist AI Sites Asset Filters API
  slug: mist-ai-sites-asset-filters-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: An Asset refers to any equipment or item that is being tracked and monitored using Bluetooth Low Energy (BLE) beacon tags. This requires the Asset Visibility subscription.
  name: Juniper Mist AI Sites Assets API
  slug: mist-ai-sites-assets-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Auto Map Assignment allows devices to be automatically assigned to maps based on their location data. These API calls can be used to manage, apply, and clear auto map assignments for devices at the si
  name: Juniper Mist AI Sites Auto Map Assignment API
  slug: mist-ai-sites-auto-map-assignment-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Sites Beacons API from Juniper Mist AI — 2 operation(s) for sites beacons.
  name: Juniper Mist AI Sites Beacons API
  slug: mist-ai-sites-beacons-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: NAC Clients are devices connected to the network and authenticated by Juniper Mist Access Assurance.
  name: Juniper Mist AI Sites Clients - NAC API
  slug: mist-ai-sites-clients-nac-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: WAN Clients are devices connected to a Juniper SRX or SSX gateway monitor or managed by Mist
  name: Juniper Mist AI Sites Clients - Wan API
  slug: mist-ai-sites-clients-wan-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Wired Clients are Wired devices connected to a Juniper switch monitored or managed by Mist.
  name: Juniper Mist AI Sites Clients - Wired API
  slug: mist-ai-sites-clients-wired-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Wireless Clients are Wi-Fi devices connected to a Juniper Mist Access Point.
  name: Juniper Mist AI Sites Clients - Wireless API
  slug: mist-ai-sites-clients-wireless-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Device Profiles at the site level can be used to get the site derived networks, meaning the org level configuration with the site variables resolved..
  name: Juniper Mist AI Sites Device Profiles API
  slug: mist-ai-sites-device-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Mist provides many ways (device_type specific template, site template, device profile, per-device) to configure devices for different kind of scenarios. The precedence goes from most specific to least
  name: Juniper Mist AI Sites Devices API
  slug: mist-ai-sites-devices-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Call for 3rd party devices
  name: Juniper Mist AI Sites Devices - Others API
  slug: mist-ai-sites-devices-others-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls specific to manage (form/delete) the SRX/SSR Clusters
  name: Juniper Mist AI Sites Devices - WAN Cluster API
  slug: mist-ai-sites-devices-wan-cluster-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls specific to the Juniper Switches managed by Mist
  name: Juniper Mist AI Sites Devices - Wired API
  slug: mist-ai-sites-devices-wired-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls specific to the Juniper Switches Virtual Chassis managed by Mist
  name: Juniper Mist AI Sites Devices - Wired - Virtual Chassis API
  slug: mist-ai-sites-devices-wired-virtual-chassis-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls specific to the Mist Access Points
  name: Juniper Mist AI Sites Devices - Wireless API
  slug: mist-ai-sites-devices-wireless-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'Site events are issues or incidents that affect site-assigned access points (aps) and radius, dhcp, and dns servers. They can be investigated and monitored using the insights dashboard in the juniper '
  name: Juniper Mist AI Sites Events API
  slug: mist-ai-sites-events-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: EVPN allows an alternative but more efficient LAN architecture utilizing VxLAN / MP-BGP - separating control plane (MAC / IP Learning) from forwarding plane. In our implementation, following the steps
  name: Juniper Mist AI Sites EVPN Topologies API
  slug: mist-ai-sites-evpn-topologies-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Gateway Templates at the site level can be used to get the site derived networks, meaning the org level configuration with the site variables resolved..
  name: Juniper Mist AI Sites Gateway Templates API
  slug: mist-ai-sites-gateway-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Guests are users who are accessing the wi-fi network as a temporary or non-permanent visitor.
  name: Juniper Mist AI Sites Guests API
  slug: mist-ai-sites-guests-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the IDP Profiles at the site level can be used to get the site derived profiles, meaning the org level configuration with the site variables resolved..
  name: Juniper Mist AI Sites IDP Profiles API
  slug: mist-ai-sites-idp-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Insights is a feature that provides an overview of network experience across the entire site, access points, or clients. It offers useful information about current conditions, such as telemetry data f
  name: Juniper Mist AI Sites Insights API
  slug: mist-ai-sites-insights-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'JSE stands for Juniper Secure Edge and it is a feature within the Mist UI that allows customers to configure Secure Cloud Connectors. With JSE, users can establish a tunnel via IPSEC protocol and use '
  name: Juniper Mist AI Sites JSE API
  slug: mist-ai-sites-jse-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Licenses at the site level can be used to get license usages for a specific site.
  name: Juniper Mist AI Sites Licenses API
  slug: mist-ai-sites-licenses-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Location Diagnostics allows users to retrieve and analyze coverage and performance data for mist access points (aps) and devices.
  name: Juniper Mist AI Sites Location API
  slug: mist-ai-sites-location-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Map Stacks are a way to group multiple maps together within a site, typically representing different floors or levels in a building. Map Stacks help organize and manage floorplans for multi-story buil
  name: Juniper Mist AI Sites Map Stacks API
  slug: mist-ai-sites-map-stacks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Site Map is a visual representation of the layout and structure of a location, such as a building or campus. It includes accurate information about the placement, positions, heights, and orientation
  name: Juniper Mist AI Sites Maps API
  slug: mist-ai-sites-maps-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: '### AP Auto-Placement AP Auto-Placement is a feature in Juniper Mist wireless assurance that automatically determines and sets the positions of Access Points (APs) on a floorplan. It saves time and si'
  name: Juniper Mist AI Sites Maps - Auto-placement API
  slug: mist-ai-sites-maps-auto-placement-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The auto zones service is a map parsing service that uses map image data to suggest spaces to designate as location zones.
  name: Juniper Mist AI Sites Maps - Auto-Zone API
  slug: mist-ai-sites-maps-auto-zone-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: MxEdges (Mist Edges) at the site level are deployed to tunnel traffic at each site due to network constraints or security concerns. They can be assigned to a specific site and configured to provide tu
  name: Juniper Mist AI Sites MxEdges API
  slug: mist-ai-sites-mxedges-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The NAC IDP allows users to integrate with various Identity Providers (IDPs) to enhance authentication and access control. Admins can configure identity providers such as microsoft EntraID, okta workf
  name: Juniper Mist AI Sites NAC Fingerprints API
  slug: mist-ai-sites-nac-fingerprints-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Network Templates at the site level can be used to get the site derived networks, meaning the org level configuration with the site variables resolved.
  name: Juniper Mist AI Sites Network Templates API
  slug: mist-ai-sites-network-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Networks at the site level can be used to get the site derived networks, meaning the org level configuration with the site variables resolved.
  name: Juniper Mist AI Sites Networks API
  slug: mist-ai-sites-networks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A multi PSK (Pre-Shared Key) is a feature that allows the use of multiple PSKs for securing network connections. It provides a simple and comprehensive way to onboard client devices without relying on
  name: Juniper Mist AI Sites Psks API
  slug: mist-ai-sites-psks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the RF Templates at the site level can be used to get the site derived configuration, meaning the org level configuration with the site variables resolved..
  name: Juniper Mist AI Sites RF Templates API
  slug: mist-ai-sites-rf-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Rf Diags is a feature in Juniper Mist location services that allows users to replay recorded sessions of the RF (radio frequency) environment. It enables users to gain an understanding of current issu
  name: Juniper Mist AI Sites Rfdiags API
  slug: mist-ai-sites-rfdiags-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'Rogues are unauthorized wireless access points that are installed on a network without authorization. They can be connected to the LAN via an ethernet cable, similar to a pc, and are typically set up '
  name: Juniper Mist AI Sites Rogues API
  slug: mist-ai-sites-rogues-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: RRM, or Radio Resource Management, is a tool used by large multi-site organizations to efficiently manage their RF spectrum. It involves making decisions on channel and power settings for access point
  name: Juniper Mist AI Sites RRM API
  slug: mist-ai-sites-rrm-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: RSSI Zones are zones based on the RSSI (Received Signal Strength Indicator, i.e. the power of the signal received by the Access Points from the Wireless Clients).
  name: Juniper Mist AI Sites RSSI Zones API
  slug: mist-ai-sites-rssi-zones-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Sky ATP Secintel Profile
  name: Juniper Mist AI Sites SecIntel Profiles API
  slug: mist-ai-sites-secintel-profiles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Service Policies at the site level can be used to get the site derived configuration, meaning the merge between the site level configuration and the org level configuration.
  name: Juniper Mist AI Sites Service Policies API
  slug: mist-ai-sites-service-policies-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Service represents an a traffic destination or an application that network users connect to. They are associated with users and networks and are used in application policies to permit or deny access
  name: Juniper Mist AI Sites Services API
  slug: mist-ai-sites-services-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Site settings refer to the configuration and management of of site within a Mist Organization. These settings include access point settings, firmware upgrade schedules, and various features such as lo
  name: Juniper Mist AI Sites Setting API
  slug: mist-ai-sites-setting-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The API Endpoints for the Site Templates at the site level can be used to get the site derived configuration, meaning the org level configuration with the site variables resolved..
  name: Juniper Mist AI Sites Site Templates API
  slug: mist-ai-sites-site-templates-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: SkyATP is a cloud-based solution that provides advanced threat protection for network security. It allows security analysts to update their defense against new attack techniques in real-time and distr
  name: Juniper Mist AI Sites Skyatp API
  slug: mist-ai-sites-skyatp-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Site SLEs, or Service-Level Expectations, are metrics used to monitor and report on the user experience of a Wireless, Wired or Wan network. They are generated through data science and machine learnin
  name: Juniper Mist AI Sites SLEs API
  slug: mist-ai-sites-sles-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Spectrum Analysis feature provides insights into the radio frequency environment, helping to identify interference and optimize wireless network performance. It allows users to monitor and analyze
  name: Juniper Mist AI Sites Spectrum Analysis API
  slug: mist-ai-sites-spectrum-analysis-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The stats are providing access to raw data about a specific type of entities.
  name: Juniper Mist AI Sites Stats API
  slug: mist-ai-sites-stats-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve the stats of the Applications used on side
  name: Juniper Mist AI Sites Stats - Apps API
  slug: mist-ai-sites-stats-apps-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Sites Stats - Assets API from Juniper Mist AI — 7 operation(s) for sites stats - assets.
  name: Juniper Mist AI Sites Stats - Assets API
  slug: mist-ai-sites-stats-assets-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Sites Stats - Beacons API from Juniper Mist AI — 1 operation(s) for sites stats - beacons.
  name: Juniper Mist AI Sites Stats - Beacons API
  slug: mist-ai-sites-stats-beacons-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve BGP Peers statistics of the Site Wen Edge Gateways at the Site level
  name: Juniper Mist AI Sites Stats - BGP Peers API
  slug: mist-ai-sites-stats-bgp-peers-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve the stats of the calls (Zoom/Teams) detected by Mist
  name: Juniper Mist AI Sites Stats - Calls API
  slug: mist-ai-sites-stats-calls-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: SDK Clients are devices that have installed an application using the Mist Software Development Kit (SDK). These clients can provide specific data and information that is not available without the inst
  name: Juniper Mist AI Sites Stats - Clients SDK API
  slug: mist-ai-sites-stats-clients-sdk-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve the stats of the wireless clients detected (connected or not connected) on this site.
  name: Juniper Mist AI Sites Stats - Clients Wireless API
  slug: mist-ai-sites-stats-clients-wireless-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Managed and Monitored Devices at the Site level
  name: Juniper Mist AI Sites Stats - Devices API
  slug: mist-ai-sites-stats-devices-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Discovered Switches at the Site level
  name: Juniper Mist AI Sites Stats - Discovered Switches API
  slug: mist-ai-sites-stats-discovered-switches-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve IoT Endpoint statistics for the current Site
  name: Juniper Mist AI Sites Stats - IoT Endpoints API
  slug: mist-ai-sites-stats-iot-endpoints-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Mist Edges at the Site level
  name: Juniper Mist AI Sites Stats - MxEdges API
  slug: mist-ai-sites-stats-mxedges-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about OSPF peers at the Site level
  name: Juniper Mist AI Sites Stats - Ospf API
  slug: mist-ai-sites-stats-ospf-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve statistics about the Wired Ports at the Site level
  name: Juniper Mist AI Sites Stats - Ports API
  slug: mist-ai-sites-stats-ports-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve WxRules statistics for the current Site
  name: Juniper Mist AI Sites Stats - WxRules API
  slug: mist-ai-sites-stats-wxrules-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve Zones statistics for the current Site
  name: Juniper Mist AI Sites Stats - Zones API
  slug: mist-ai-sites-stats-zones-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Synthetic Tests (Marvis Minis) are a feature of Juniper Networks' Mist platform, designed to proactively identify and resolve network issues before they impact users by simulating user connections and
  name: Juniper Mist AI Sites Synthetic Tests API
  slug: mist-ai-sites-synthetic-tests-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: The Site UI Settings are used to configure the site Network and Analytics reports
  name: Juniper Mist AI Sites UI Settings API
  slug: mist-ai-sites-ui-settings-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A vBeacon is a virtual beacon that is created and configured on a floorplan and are configured with a name and message It is a Mist patented technology that provides proximity-related notifications to
  name: Juniper Mist AI Sites vBeacons API
  slug: mist-ai-sites-vbeacons-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve the list of Org VPNs configuration available for the Site
  name: Juniper Mist AI Sites VPNs API
  slug: mist-ai-sites-vpns-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to retrieve WAN Assurance statistics about the WAN Usage
  name: Juniper Mist AI Sites WAN Usages API
  slug: mist-ai-sites-wan-usages-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Site Webhook is a configuration that allows real-time events and data from a specific site to be pushed to a provided url. It enables the collection of information about various topics such as devic
  name: Juniper Mist AI Sites Webhooks API
  slug: mist-ai-sites-webhooks-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Site Wlan is a wireless local area network that is configured and applied to a specific site within an organization. It allows for the creation and management of wireless network settings, such as S
  name: Juniper Mist AI Sites Wlans API
  slug: mist-ai-sites-wlans-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: Site WxRules are a set of rules, restrictions, and settings that can be applied to WLANs within a specific site. These policies determine how the devices and traffic are treated by the network and can
  name: Juniper Mist AI Sites WxRules API
  slug: mist-ai-sites-wxrules-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: 'Wxtags are tags or groups that can be created and used within a specific site. They are used to classify users and resources and can be applied to Access Points, WLAN configurations or WxRules within '
  name: Juniper Mist AI Sites WxTags API
  slug: mist-ai-sites-wxtags-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A WxLan Tunnel (WxTunnel) are used to create a secure connection between Juniper Mist Access Points and third-party VPN concentrators using protocols such as L2TPv3 or dmvpn. These tunnels allow for t
  name: Juniper Mist AI Sites WxTunnels API
  slug: mist-ai-sites-wxtunnels-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: A Zone is a custom area defined by a user on a floor plan. Zones can be used for capturing entry and exit events of clients, assets, and sdk clients, providing insights such as wait time and the numbe
  name: Juniper Mist AI Sites Zones API
  slug: mist-ai-sites-zones-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools. Some API Calls can be used with any type of devices (Access Points, Switches and Gateways), and some others may be limited to some types of devices (e.g
  name: Juniper Mist AI Utilities Common API
  slug: mist-ai-utilities-common-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools specific to Wired Assurance
  name: Juniper Mist AI Utilities LAN API
  slug: mist-ai-utilities-lan-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools specific to Asset Tracking and User Management
  name: Juniper Mist AI Utilities Location API
  slug: mist-ai-utilities-location-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools specific to Mx Edges
  name: Juniper Mist AI Utilities MxEdge API
  slug: mist-ai-utilities-mxedge-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to start, stop or managed Packet Captures at the device level
  name: Juniper Mist AI Utilities PCAPs API
  slug: mist-ai-utilities-pcaps-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls used to manage device upgrades for a single device, at the site level or at the organization level.
  name: Juniper Mist AI Utilities Upgrade API
  slug: mist-ai-utilities-upgrade-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools specific to WAN Assurance
  name: Juniper Mist AI Utilities WAN API
  slug: mist-ai-utilities-wan-api
- baseURL: https://api.mist.com/api/v1
  baseurl_source: declared
  description: API Calls to use Devices Troubleshooting tools specific to Wireless Assurance
  name: Juniper Mist AI Utilities Wi-Fi API
  slug: mist-ai-utilities-wi-fi-api
- baseURL: https://api.mist.com
  baseurl_source: declared
  description: API Calls specific to AOS-CX (Aruba Operating System - CX) devices
  name: Juniper Mist AI Orgs Devices - AOSCX API
  slug: mist-ai-orgs-devices-aoscx-api
- baseURL: https://api.mist.com
  baseurl_source: declared
  description: API Calls specific to EdgeConnect devices
  name: Juniper Mist AI Orgs Devices - EdgeConnect API
  slug: mist-ai-orgs-devices-edgeconnect-api
- baseURL: https://api.mist.com
  baseurl_source: declared
  description: Search and count client device fingerprint records (family, manufacturer, model, and OS) inferred by Mist NAC insights across the organization.
  name: Juniper Mist AI Orgs NAC Fingerprints API
  slug: mist-ai-orgs-nac-fingerprints-api
- baseURL: https://api.mist.com
  baseurl_source: declared
  description: API tokens with `oauth_enabled` set can be used as OAuth2 clients. This enables third-party applications (including MCP integrations) to obtain short-lived access tokens on behalf of a user, with expl
  name: Juniper Mist AI Orgs OAuth2 API
  slug: mist-ai-orgs-oauth2-api
- baseURL: https://api.mist.com
  baseurl_source: declared
  description: Security Zones are Org-level zones used by SRX gateways. The zone `name` is used as the security zone name on the device, and Networks can reference a zone through their `zone_id`.
  name: Juniper Mist AI Orgs Security Zones API
  slug: mist-ai-orgs-security-zones-api
- baseURL: https://api.mist.com
  baseurl_source: declared
  description: API Calls to retrieve statistics about Marvis Clients at the Org level
  name: Juniper Mist AI Orgs Stats - Marvis Clients API
  slug: mist-ai-orgs-stats-marvis-clients-api
- baseURL: https://api.mist.com
  baseurl_source: declared
  description: API Calls to retrieve statistics about the VTEP Peers (EVPN/VXLAN) at the Org level
  name: Juniper Mist AI Orgs Stats - VTEP Peers API
  slug: mist-ai-orgs-stats-vtep-peers-api
- baseURL: https://api.mist.com
  baseurl_source: declared
  description: Zone Policies are Org-level policies that allow or deny traffic from source zones to destination zones for tenants and services.
  name: Juniper Mist AI Orgs Zone Policies API
  slug: mist-ai-orgs-zone-policies-api
- baseURL: https://api.mist.com
  baseurl_source: declared
  description: Marvis Config Actions are config changes injected by Marvis into network devices. These actions can be searched, counted, deleted, and given feedback.
  name: Juniper Mist AI Sites Marvis Configs API
  slug: mist-ai-sites-marvis-configs-api
- baseURL: https://api.mist.com
  baseurl_source: declared
  description: Security Zones are Org-level zones used by SRX gateways. This tag provides the Security Zones derived for a Site
  name: Juniper Mist AI Sites Security Zones API
  slug: mist-ai-sites-security-zones-api
- baseURL: https://api.mist.com
  baseurl_source: declared
  description: API Calls to retrieve statistics about the VTEP Peers (EVPN/VXLAN) at the Site level
  name: Juniper Mist AI Sites Stats - VTEP Peers API
  slug: mist-ai-sites-stats-vtep-peers-api
- baseURL: https://api.mist.com
  baseurl_source: declared
  description: Zone Policies are Org-level policies that allow or deny traffic from source zones to destination zones for tenants and services. This tag provides the Zone Policies derived for a Site
  name: Juniper Mist AI Sites Zone Policies API
  slug: mist-ai-sites-zone-policies-api
artifact_total: 671
asyncapis:
- description: ''
  name: Mist Ai Webhooks
  slug: mist-ai-webhooks
collections:
- collection_type: open
  name: Mist Admins API
  slug: open-mist-ai-admins-api
- collection_type: open
  name: Mist Admins Admins Login API
  slug: open-mist-ai-admins-login-api
- collection_type: open
  name: Mist Admins Admins Login - OAuth2 API
  slug: open-mist-ai-admins-login-oauth2-api
- collection_type: open
  name: Mist Admins Admins Logout API
  slug: open-mist-ai-admins-logout-api
- collection_type: open
  name: Mist Admins Admins Lookup API
  slug: open-mist-ai-admins-lookup-api
- collection_type: open
  name: Mist Admins Admins Recover Password API
  slug: open-mist-ai-admins-recover-password-api
- collection_type: open
  name: Mist Admins Constants Definitions API
  slug: open-mist-ai-constants-definitions-api
- collection_type: open
  name: Mist Admins Constants Events API
  slug: open-mist-ai-constants-events-api
- collection_type: open
  name: Mist Admins Constants Models API
  slug: open-mist-ai-constants-models-api
- collection_type: open
  name: Mist Admins Installer API
  slug: open-mist-ai-installer-api
- collection_type: open
  name: Mist Admins MSPs Admins API
  slug: open-mist-ai-msps-admins-api
- collection_type: open
  name: Mist Admins MSPs API
  slug: open-mist-ai-msps-api
- collection_type: open
  name: Mist Admins MSPs Inventory API
  slug: open-mist-ai-msps-inventory-api
- collection_type: open
  name: Mist Admins MSPs Licenses API
  slug: open-mist-ai-msps-licenses-api
- collection_type: open
  name: Mist Admins MSPs Logo API
  slug: open-mist-ai-msps-logo-api
- collection_type: open
  name: Mist Admins MSPs Logs API
  slug: open-mist-ai-msps-logs-api
- collection_type: open
  name: Mist Admins MSPs Marvis API
  slug: open-mist-ai-msps-marvis-api
- collection_type: open
  name: Mist Admins MSPs Org Groups API
  slug: open-mist-ai-msps-org-groups-api
- collection_type: open
  name: Mist Admins MSPs Orgs API
  slug: open-mist-ai-msps-orgs-api
- collection_type: open
  name: Mist Admins MSPs SLEs API
  slug: open-mist-ai-msps-sles-api
- collection_type: open
  name: Mist Admins MSPs SSO API
  slug: open-mist-ai-msps-sso-api
- collection_type: open
  name: Mist Admins MSPs SSO Roles API
  slug: open-mist-ai-msps-sso-roles-api
- collection_type: open
  name: Mist Admins MSPs Tickets API
  slug: open-mist-ai-msps-tickets-api
- collection_type: open
  name: Mist Admins Orgs Admins API
  slug: open-mist-ai-orgs-admins-api
- collection_type: open
  name: Mist Admins Orgs Advanced Anti Malware Profiles API
  slug: open-mist-ai-orgs-advanced-anti-malware-profiles-api
- collection_type: open
  name: Mist Admins Orgs Alarm Templates API
  slug: open-mist-ai-orgs-alarm-templates-api
- collection_type: open
  name: Mist Admins Orgs Alarms API
  slug: open-mist-ai-orgs-alarms-api
- collection_type: open
  name: Mist Admins Orgs Antivirus Profiles API
  slug: open-mist-ai-orgs-antivirus-profiles-api
- collection_type: open
  name: Mist Admins Orgs AP Templates API
  slug: open-mist-ai-orgs-ap-templates-api
- collection_type: open
  name: Mist Admins Orgs API Tokens API
  slug: open-mist-ai-orgs-api-tokens-api
- collection_type: open
  name: Mist Admins Orgs API
  slug: open-mist-ai-orgs-api
- collection_type: open
  name: Mist Admins Orgs Asset Filters API
  slug: open-mist-ai-orgs-asset-filters-api
- collection_type: open
  name: Mist Admins Orgs Assets API
  slug: open-mist-ai-orgs-assets-api
- collection_type: open
  name: Mist Admins Orgs Cert API
  slug: open-mist-ai-orgs-cert-api
- collection_type: open
  name: Mist Admins Orgs Clients - Marvis API
  slug: open-mist-ai-orgs-clients-marvis-api
- collection_type: open
  name: Mist Admins Orgs Clients - NAC API
  slug: open-mist-ai-orgs-clients-nac-api
- collection_type: open
  name: Mist Admins Orgs Clients - SDK API
  slug: open-mist-ai-orgs-clients-sdk-api
- collection_type: open
  name: Mist Admins Orgs Clients - Wan API
  slug: open-mist-ai-orgs-clients-wan-api
- collection_type: open
  name: Mist Admins Orgs Clients - Wired API
  slug: open-mist-ai-orgs-clients-wired-api
- collection_type: open
  name: Mist Admins Orgs Clients - Wireless API
  slug: open-mist-ai-orgs-clients-wireless-api
- collection_type: open
  name: Mist Admins Orgs CRL API
  slug: open-mist-ai-orgs-crl-api
- collection_type: open
  name: Mist Admins Orgs Device Profiles API
  slug: open-mist-ai-orgs-device-profiles-api
- collection_type: open
  name: Mist Admins Orgs Devices - AOS API
  slug: open-mist-ai-orgs-devices-aos-api
- collection_type: open
  name: Mist Admins Orgs Devices API
  slug: open-mist-ai-orgs-devices-api
- collection_type: open
  name: Mist Admins Orgs Devices - Others API
  slug: open-mist-ai-orgs-devices-others-api
- collection_type: open
  name: Mist Admins Orgs Devices - SSR API
  slug: open-mist-ai-orgs-devices-ssr-api
- collection_type: open
  name: Mist Admins Orgs Events API
  slug: open-mist-ai-orgs-events-api
- collection_type: open
  name: Mist Admins Orgs EVPN Topologies API
  slug: open-mist-ai-orgs-evpn-topologies-api
- collection_type: open
  name: Mist Admins Orgs Gateway Templates API
  slug: open-mist-ai-orgs-gateway-templates-api
- collection_type: open
  name: Mist Admins Orgs Guests API
  slug: open-mist-ai-orgs-guests-api
- collection_type: open
  name: Mist Admins Orgs IDP Profiles API
  slug: open-mist-ai-orgs-idp-profiles-api
- collection_type: open
  name: Mist Admins Orgs Integration Cradlepoint API
  slug: open-mist-ai-orgs-integration-cradlepoint-api
- collection_type: open
  name: Mist Admins Orgs Integration JSE API
  slug: open-mist-ai-orgs-integration-jse-api
- collection_type: open
  name: Mist Admins Orgs Integration Juniper API
  slug: open-mist-ai-orgs-integration-juniper-api
- collection_type: open
  name: Mist Admins Orgs Integration SkyATP API
  slug: open-mist-ai-orgs-integration-skyatp-api
- collection_type: open
  name: Mist Admins Orgs Integration Zscaler API
  slug: open-mist-ai-orgs-integration-zscaler-api
- collection_type: open
  name: Mist Admins Orgs Inventory API
  slug: open-mist-ai-orgs-inventory-api
- collection_type: open
  name: Mist Admins Orgs JSI API
  slug: open-mist-ai-orgs-jsi-api
- collection_type: open
  name: Mist Admins Orgs Licenses API
  slug: open-mist-ai-orgs-licenses-api
- collection_type: open
  name: Mist Admins Orgs Linked Applications API
  slug: open-mist-ai-orgs-linked-applications-api
- collection_type: open
  name: Mist Admins Orgs Logs API
  slug: open-mist-ai-orgs-logs-api
- collection_type: open
  name: Mist Admins Orgs Maps API
  slug: open-mist-ai-orgs-maps-api
- collection_type: open
  name: Mist Admins Orgs Marvis API
  slug: open-mist-ai-orgs-marvis-api
- collection_type: open
  name: Mist Admins Orgs Marvis Invites API
  slug: open-mist-ai-orgs-marvis-invites-api
- collection_type: open
  name: Mist Admins Orgs MxClusters API
  slug: open-mist-ai-orgs-mxclusters-api
- collection_type: open
  name: Mist Admins Orgs MxEdges API
  slug: open-mist-ai-orgs-mxedges-api
- collection_type: open
  name: Mist Admins Orgs MxTunnels API
  slug: open-mist-ai-orgs-mxtunnels-api
- collection_type: open
  name: Mist Admins Orgs NAC CRL API
  slug: open-mist-ai-orgs-nac-crl-api
- collection_type: open
  name: Mist Admins Orgs NAC IDP API
  slug: open-mist-ai-orgs-nac-idp-api
- collection_type: open
  name: Mist Admins Orgs NAC Portals API
  slug: open-mist-ai-orgs-nac-portals-api
- collection_type: open
  name: Mist Admins Orgs NAC Rules API
  slug: open-mist-ai-orgs-nac-rules-api
- collection_type: open
  name: Mist Admins Orgs NAC Tags API
  slug: open-mist-ai-orgs-nac-tags-api
- collection_type: open
  name: Mist Admins Orgs Network Templates API
  slug: open-mist-ai-orgs-network-templates-api
- collection_type: open
  name: Mist Admins Orgs Networks API
  slug: open-mist-ai-orgs-networks-api
- collection_type: open
  name: Mist Admins Orgs Premium Analytics API
  slug: open-mist-ai-orgs-premium-analytics-api
- collection_type: open
  name: Mist Admins Orgs Psk Portals API
  slug: open-mist-ai-orgs-psk-portals-api
- collection_type: open
  name: Mist Admins Orgs Psks API
  slug: open-mist-ai-orgs-psks-api
- collection_type: open
  name: Mist Admins Orgs Reports API
  slug: open-mist-ai-orgs-reports-api
- collection_type: open
  name: Mist Admins Orgs RF Templates API
  slug: open-mist-ai-orgs-rf-templates-api
- collection_type: open
  name: Mist Admins Orgs SCEP API
  slug: open-mist-ai-orgs-scep-api
- collection_type: open
  name: Mist Admins Orgs SDK Invites API
  slug: open-mist-ai-orgs-sdk-invites-api
- collection_type: open
  name: Mist Admins Orgs SDK Templates API
  slug: open-mist-ai-orgs-sdk-templates-api
- collection_type: open
  name: Mist Admins Orgs SecIntel Profiles API
  slug: open-mist-ai-orgs-secintel-profiles-api
- collection_type: open
  name: Mist Admins Orgs Security Policies API
  slug: open-mist-ai-orgs-security-policies-api
- collection_type: open
  name: Mist Admins Orgs Service Policies API
  slug: open-mist-ai-orgs-service-policies-api
- collection_type: open
  name: Mist Admins Orgs Services API
  slug: open-mist-ai-orgs-services-api
- collection_type: open
  name: Mist Admins Orgs Setting API
  slug: open-mist-ai-orgs-setting-api
- collection_type: open
  name: Mist Admins Orgs Site Templates API
  slug: open-mist-ai-orgs-site-templates-api
- collection_type: open
  name: Mist Admins Orgs Sitegroups API
  slug: open-mist-ai-orgs-sitegroups-api
- collection_type: open
  name: Mist Admins Orgs Sites API
  slug: open-mist-ai-orgs-sites-api
- collection_type: open
  name: Mist Admins Orgs SLEs API
  slug: open-mist-ai-orgs-sles-api
- collection_type: open
  name: Mist Admins Orgs SSO API
  slug: open-mist-ai-orgs-sso-api
- collection_type: open
  name: Mist Admins Orgs SSO Roles API
  slug: open-mist-ai-orgs-sso-roles-api
- collection_type: open
  name: Mist Admins Orgs Stats API
  slug: open-mist-ai-orgs-stats-api
- collection_type: open
  name: Mist Admins Orgs Stats - Assets API
  slug: open-mist-ai-orgs-stats-assets-api
- collection_type: open
  name: Mist Admins Orgs Stats - BGP Peers API
  slug: open-mist-ai-orgs-stats-bgp-peers-api
- collection_type: open
  name: Mist Admins Orgs Stats - Devices API
  slug: open-mist-ai-orgs-stats-devices-api
- collection_type: open
  name: Mist Admins Orgs Stats - MxEdges API
  slug: open-mist-ai-orgs-stats-mxedges-api
- collection_type: open
  name: Mist Admins Orgs Stats - Ospf API
  slug: open-mist-ai-orgs-stats-ospf-api
- collection_type: open
  name: Mist Admins Orgs Stats - Other Devices API
  slug: open-mist-ai-orgs-stats-other-devices-api
- collection_type: open
  name: Mist Admins Orgs Stats - Ports API
  slug: open-mist-ai-orgs-stats-ports-api
- collection_type: open
  name: Mist Admins Orgs Stats - Sites API
  slug: open-mist-ai-orgs-stats-sites-api
- collection_type: open
  name: Mist Admins Orgs Stats - Tunnels API
  slug: open-mist-ai-orgs-stats-tunnels-api
- collection_type: open
  name: Mist Admins Orgs Stats - VPN Peers API
  slug: open-mist-ai-orgs-stats-vpn-peers-api
- collection_type: open
  name: Mist Admins Orgs Tickets API
  slug: open-mist-ai-orgs-tickets-api
- collection_type: open
  name: Mist Admins Orgs UI Settings API
  slug: open-mist-ai-orgs-ui-settings-api
- collection_type: open
  name: Mist Admins Orgs User MACs API
  slug: open-mist-ai-orgs-user-macs-api
- collection_type: open
  name: Mist Admins Orgs Vars API
  slug: open-mist-ai-orgs-vars-api
- collection_type: open
  name: Mist Admins Orgs VPNs API
  slug: open-mist-ai-orgs-vpns-api
- collection_type: open
  name: Mist Admins Orgs Webhooks API
  slug: open-mist-ai-orgs-webhooks-api
- collection_type: open
  name: Mist Admins Orgs WLAN Templates API
  slug: open-mist-ai-orgs-wlan-templates-api
- collection_type: open
  name: Mist Admins Orgs Wlans API
  slug: open-mist-ai-orgs-wlans-api
- collection_type: open
  name: Mist Admins Orgs WxRules API
  slug: open-mist-ai-orgs-wxrules-api
- collection_type: open
  name: Mist Admins Orgs WxTags API
  slug: open-mist-ai-orgs-wxtags-api
- collection_type: open
  name: Mist Admins Orgs WxTunnels API
  slug: open-mist-ai-orgs-wxtunnels-api
- collection_type: open
  name: Mist Admins Self Account API
  slug: open-mist-ai-self-account-api
- collection_type: open
  name: Mist Admins Self Alarms API
  slug: open-mist-ai-self-alarms-api
- collection_type: open
  name: Mist Admins Self API Token API
  slug: open-mist-ai-self-api-token-api
- collection_type: open
  name: Mist Admins Self Audit Logs API
  slug: open-mist-ai-self-audit-logs-api
- collection_type: open
  name: Mist Admins Self MFA API
  slug: open-mist-ai-self-mfa-api
- collection_type: open
  name: Mist Admins Self OAuth2 API
  slug: open-mist-ai-self-oauth2-api
- collection_type: open
  name: Mist Admins Sites Advanced Anti Malware Profiles API
  slug: open-mist-ai-sites-advanced-anti-malware-profiles-api
- collection_type: open
  name: Mist Admins Sites Alarms API
  slug: open-mist-ai-sites-alarms-api
- collection_type: open
  name: Mist Admins Sites Anomaly API
  slug: open-mist-ai-sites-anomaly-api
- collection_type: open
  name: Mist Admins Sites Antivirus Profiles API
  slug: open-mist-ai-sites-antivirus-profiles-api
- collection_type: open
  name: Mist Admins Sites AP Templates API
  slug: open-mist-ai-sites-ap-templates-api
- collection_type: open
  name: Mist Admins Sites API
  slug: open-mist-ai-sites-api
- collection_type: open
  name: Mist Admins Sites Applications API
  slug: open-mist-ai-sites-applications-api
- collection_type: open
  name: Mist Admins Sites Asset Filters API
  slug: open-mist-ai-sites-asset-filters-api
- collection_type: open
  name: Mist Admins Sites Assets API
  slug: open-mist-ai-sites-assets-api
- collection_type: open
  name: Mist Admins Sites Auto Map Assignment API
  slug: open-mist-ai-sites-auto-map-assignment-api
- collection_type: open
  name: Mist Admins Sites Beacons API
  slug: open-mist-ai-sites-beacons-api
- collection_type: open
  name: Mist Admins Sites Clients - NAC API
  slug: open-mist-ai-sites-clients-nac-api
- collection_type: open
  name: Mist Admins Sites Clients - Wan API
  slug: open-mist-ai-sites-clients-wan-api
- collection_type: open
  name: Mist Admins Sites Clients - Wired API
  slug: open-mist-ai-sites-clients-wired-api
- collection_type: open
  name: Mist Admins Sites Clients - Wireless API
  slug: open-mist-ai-sites-clients-wireless-api
- collection_type: open
  name: Mist Admins Sites Device Profiles API
  slug: open-mist-ai-sites-device-profiles-api
- collection_type: open
  name: Mist Admins Sites Devices API
  slug: open-mist-ai-sites-devices-api
- collection_type: open
  name: Mist Admins Sites Devices - Others API
  slug: open-mist-ai-sites-devices-others-api
- collection_type: open
  name: Mist Admins Sites Devices - WAN Cluster API
  slug: open-mist-ai-sites-devices-wan-cluster-api
- collection_type: open
  name: Mist Admins Sites Devices - Wired API
  slug: open-mist-ai-sites-devices-wired-api
- collection_type: open
  name: Mist Admins Sites Devices - Wired - Virtual Chassis API
  slug: open-mist-ai-sites-devices-wired-virtual-chassis-api
- collection_type: open
  name: Mist Admins Sites Devices - Wireless API
  slug: open-mist-ai-sites-devices-wireless-api
- collection_type: open
  name: Mist Admins Sites Events API
  slug: open-mist-ai-sites-events-api
- collection_type: open
  name: Mist Admins Sites EVPN Topologies API
  slug: open-mist-ai-sites-evpn-topologies-api
- collection_type: open
  name: Mist Admins Sites Gateway Templates API
  slug: open-mist-ai-sites-gateway-templates-api
- collection_type: open
  name: Mist Admins Sites Guests API
  slug: open-mist-ai-sites-guests-api
- collection_type: open
  name: Mist Admins Sites IDP Profiles API
  slug: open-mist-ai-sites-idp-profiles-api
- collection_type: open
  name: Mist Admins Sites Insights API
  slug: open-mist-ai-sites-insights-api
- collection_type: open
  name: Mist Admins Sites JSE API
  slug: open-mist-ai-sites-jse-api
- collection_type: open
  name: Mist Admins Sites Licenses API
  slug: open-mist-ai-sites-licenses-api
- collection_type: open
  name: Mist Admins Sites Location API
  slug: open-mist-ai-sites-location-api
- collection_type: open
  name: Mist Admins Sites Map Stacks API
  slug: open-mist-ai-sites-map-stacks-api
- collection_type: open
  name: Mist Admins Sites Maps API
  slug: open-mist-ai-sites-maps-api
- collection_type: open
  name: Mist Admins Sites Maps - Auto-placement API
  slug: open-mist-ai-sites-maps-auto-placement-api
- collection_type: open
  name: Mist Admins Sites Maps - Auto-Zone API
  slug: open-mist-ai-sites-maps-auto-zone-api
- collection_type: open
  name: Mist Admins Sites MxEdges API
  slug: open-mist-ai-sites-mxedges-api
- collection_type: open
  name: Mist Admins Sites NAC Fingerprints API
  slug: open-mist-ai-sites-nac-fingerprints-api
- collection_type: open
  name: Mist Admins Sites Network Templates API
  slug: open-mist-ai-sites-network-templates-api
- collection_type: open
  name: Mist Admins Sites Networks API
  slug: open-mist-ai-sites-networks-api
- collection_type: open
  name: Mist Admins Sites Psks API
  slug: open-mist-ai-sites-psks-api
- collection_type: open
  name: Mist Admins Sites RF Templates API
  slug: open-mist-ai-sites-rf-templates-api
- collection_type: open
  name: Mist Admins Sites Rfdiags API
  slug: open-mist-ai-sites-rfdiags-api
- collection_type: open
  name: Mist Admins Sites Rogues API
  slug: open-mist-ai-sites-rogues-api
- collection_type: open
  name: Mist Admins Sites RRM API
  slug: open-mist-ai-sites-rrm-api
- collection_type: open
  name: Mist Admins Sites RSSI Zones API
  slug: open-mist-ai-sites-rssi-zones-api
- collection_type: open
  name: Mist Admins Sites SecIntel Profiles API
  slug: open-mist-ai-sites-secintel-profiles-api
- collection_type: open
  name: Mist Admins Sites Service Policies API
  slug: open-mist-ai-sites-service-policies-api
- collection_type: open
  name: Mist Admins Sites Services API
  slug: open-mist-ai-sites-services-api
- collection_type: open
  name: Mist Admins Sites Setting API
  slug: open-mist-ai-sites-setting-api
- collection_type: open
  name: Mist Admins Sites Site Templates API
  slug: open-mist-ai-sites-site-templates-api
- collection_type: open
  name: Mist Admins Sites Skyatp API
  slug: open-mist-ai-sites-skyatp-api
- collection_type: open
  name: Mist Admins Sites SLEs API
  slug: open-mist-ai-sites-sles-api
- collection_type: open
  name: Mist Admins Sites Spectrum Analysis API
  slug: open-mist-ai-sites-spectrum-analysis-api
- collection_type: open
  name: Mist Admins Sites Stats API
  slug: open-mist-ai-sites-stats-api
- collection_type: open
  name: Mist Admins Sites Stats - Apps API
  slug: open-mist-ai-sites-stats-apps-api
- collection_type: open
  name: Mist Admins Sites Stats - Assets API
  slug: open-mist-ai-sites-stats-assets-api
- collection_type: open
  name: Mist Admins Sites Stats - Beacons API
  slug: open-mist-ai-sites-stats-beacons-api
- collection_type: open
  name: Mist Admins Sites Stats - BGP Peers API
  slug: open-mist-ai-sites-stats-bgp-peers-api
- collection_type: open
  name: Mist Admins Sites Stats - Calls API
  slug: open-mist-ai-sites-stats-calls-api
- collection_type: open
  name: Mist Admins Sites Stats - Clients SDK API
  slug: open-mist-ai-sites-stats-clients-sdk-api
- collection_type: open
  name: Mist Admins Sites Stats - Clients Wireless API
  slug: open-mist-ai-sites-stats-clients-wireless-api
- collection_type: open
  name: Mist Admins Sites Stats - Devices API
  slug: open-mist-ai-sites-stats-devices-api
- collection_type: open
  name: Mist Admins Sites Stats - Discovered Switches API
  slug: open-mist-ai-sites-stats-discovered-switches-api
- collection_type: open
  name: Mist Admins Sites Stats - IoT Endpoints API
  slug: open-mist-ai-sites-stats-iot-endpoints-api
- collection_type: open
  name: Mist Admins Sites Stats - MxEdges API
  slug: open-mist-ai-sites-stats-mxedges-api
- collection_type: open
  name: Mist Admins Sites Stats - Ospf API
  slug: open-mist-ai-sites-stats-ospf-api
- collection_type: open
  name: Mist Admins Sites Stats - Ports API
  slug: open-mist-ai-sites-stats-ports-api
- collection_type: open
  name: Mist Admins Sites Stats - WxRules API
  slug: open-mist-ai-sites-stats-wxrules-api
- collection_type: open
  name: Mist Admins Sites Stats - Zones API
  slug: open-mist-ai-sites-stats-zones-api
- collection_type: open
  name: Mist Admins Sites Synthetic Tests API
  slug: open-mist-ai-sites-synthetic-tests-api
- collection_type: open
  name: Mist Admins Sites UI Settings API
  slug: open-mist-ai-sites-ui-settings-api
- collection_type: open
  name: Mist Admins Sites vBeacons API
  slug: open-mist-ai-sites-vbeacons-api
- collection_type: open
  name: Mist Admins Sites VPNs API
  slug: open-mist-ai-sites-vpns-api
- collection_type: open
  name: Mist Admins Sites WAN Usages API
  slug: open-mist-ai-sites-wan-usages-api
- collection_type: open
  name: Mist Admins Sites Webhooks API
  slug: open-mist-ai-sites-webhooks-api
- collection_type: open
  name: Mist Admins Sites Wlans API
  slug: open-mist-ai-sites-wlans-api
- collection_type: open
  name: Mist Admins Sites WxRules API
  slug: open-mist-ai-sites-wxrules-api
- collection_type: open
  name: Mist Admins Sites WxTags API
  slug: open-mist-ai-sites-wxtags-api
- collection_type: open
  name: Mist Admins Sites WxTunnels API
  slug: open-mist-ai-sites-wxtunnels-api
- collection_type: open
  name: Mist Admins Sites Zones API
  slug: open-mist-ai-sites-zones-api
- collection_type: open
  name: Mist Admins Utilities Common API
  slug: open-mist-ai-utilities-common-api
- collection_type: open
  name: Mist Admins Utilities LAN API
  slug: open-mist-ai-utilities-lan-api
- collection_type: open
  name: Mist Admins Utilities Location API
  slug: open-mist-ai-utilities-location-api
- collection_type: open
  name: Mist Admins Utilities MxEdge API
  slug: open-mist-ai-utilities-mxedge-api
- collection_type: open
  name: Mist Admins Utilities PCAPs API
  slug: open-mist-ai-utilities-pcaps-api
- collection_type: open
  name: Mist Admins Utilities Upgrade API
  slug: open-mist-ai-utilities-upgrade-api
- collection_type: open
  name: Mist Admins Utilities WAN API
  slug: open-mist-ai-utilities-wan-api
- collection_type: open
  name: Mist Admins Utilities Wi-Fi API
  slug: open-mist-ai-utilities-wi-fi-api
- collection_type: open
  name: Mist API
  slug: open-mist-ai
common:
- group: operate
  href: https://artifacts.apis.io/mist-ai/changelog/mist-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mist-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/mist-ai/conventions/mist-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mist-ai-conventions.yml
- group: docs
  title: ''
  type: APIReference
  url: https://networkingdocs.hpe.com/documentation/us/en/software/mist/api/http/api/
- group: design
  href: https://artifacts.apis.io/mist-ai/rules/mist-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mist-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/mist-ai/json-ld/mist-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mist-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/mist-ai/vocabulary/mist-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mist-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mist-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mist-ai/asyncapi/mist-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mist-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/mist-ai/data-model/mist-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mist-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/mist-ai/errors/mist-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mist-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mist-ai/conformance/mist-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mist-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/mist-ai/hosts/mist-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mist-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mist-ai/vendors/mist-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mist-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/mist-ai/packages/mist-ai-packages.yml
  title: ''
  type: Packages
  url: packages/mist-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.juniper.net/
- group: other
  href: https://artifacts.apis.io/mist-ai/capabilities/mist-ai-capability-edges.yml
  title: Juniper Mist AI Business Capability Map
  type: CapabilityMap
  url: capabilities/mist-ai-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/mistsys/mist_openapi/issues
- group: commercial
  title: MIT
  type: License
  url: https://github.com/mistsys/mist_openapi/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/mist-ai/agentic-access/mist-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mist-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mist-ai/security/mist-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mist-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mist-ai/authentication/mist-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mist-ai-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.mist.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.juniper.net/documentation/product/us/en/mist/
- group: docs
  title: Mist API Reference
  type: Documentation
  url: https://www.juniper.net/documentation/us/en/software/mist/api/http/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.juniper.net/documentation/us/en/software/mist/api/http/getting-started/how-to-get-started
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mist.com/
- group: operate
  title: ''
  type: Support
  url: https://www.mist.com/support/
- group: docs
  title: Mist Configuration Guides
  type: Documentation
  url: https://www.juniper.net/documentation/us/en/software/mist/mist-wireless/index.html
- group: docs
  title: Mist Wired Assurance Configuration
  type: Documentation
  url: https://www.juniper.net/documentation/us/en/software/mist/mist-wired/index.html
- group: docs
  title: Mist WAN Assurance Configuration
  type: Documentation
  url: https://www.juniper.net/documentation/us/en/software/mist/mist-wan-assurance/index.html
- group: docs
  title: Mist Access Assurance Configuration
  type: Documentation
  url: https://www.juniper.net/documentation/us/en/software/mist/mist-access-assurance/index.html
- group: learn
  title: Mist Training Portal
  type: Training
  url: https://learningportal.juniper.net/juniper/user_activity_info.aspx?id=11584
- group: operate
  title: Mist Community
  type: Forums
  url: https://community.juniper.net/communities/community-home?CommunityKey=eef41fa9-dd0c-4eaf-93b6-94f08a0bf09a
- group: build
  title: Mist Systems GitHub
  type: GitHubOrganization
  url: https://github.com/mistsys
- group: build
  title: Mist Automation & Programmability
  type: GitHubOrganization
  url: https://github.com/Mist-Automation-Programmability
- group: build
  title: Juniper Networks GitHub
  type: GitHubOrganization
  url: https://github.com/Juniper
- group: build
  title: Mist OpenAPI 3.1 Specification
  type: SourceCode
  url: https://github.com/mistsys/mist_openapi
- group: build
  title: Terraform Provider for Juniper Mist
  type: SDKs
  url: https://github.com/Juniper/terraform-provider-mist
- group: build
  title: Terraform Mist Modules
  type: SDKs
  url: https://github.com/Juniper/terraform-mist-modules
- group: build
  title: Mist iOS Indoor Location SDK (VBLE)
  type: SDKs
  url: https://github.com/mistsys/mist-vble-ios-sdk
- group: build
  title: Mist Android Indoor Location SDK (VBLE)
  type: SDKs
  url: https://github.com/mistsys/mist-vble-android-sdk
- group: build
  title: Mist Browser Extension
  type: Tools
  url: https://github.com/Mist-Automation-Programmability/mist_browser_extension
- group: build
  title: Mist PSK Manager
  type: Tools
  url: https://github.com/Mist-Automation-Programmability/mist_psk
- group: build
  title: Mist Switch Operator
  type: Tools
  url: https://github.com/Mist-Automation-Programmability/mist_switch_operator
- group: build
  title: Mist Switch Converter
  type: Tools
  url: https://github.com/Mist-Automation-Programmability/mist_switch_converter
- group: build
  title: Mist API Cookbook
  type: CodeExamples
  url: https://github.com/Mist-Automation-Programmability/Mist-API-Cookbook
- group: build
  title: Mist WebSocket Examples
  type: CodeExamples
  url: https://github.com/Mist-Automation-Programmability/mist_websocket_examples
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.juniper.net/us/en/legal-notices.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.juniper.net/us/en/privacy-policy.html
- group: company
  title: ''
  type: Blog
  url: https://blogs.juniper.net/category/mist
- group: operate
  title: Mist API Changelog
  type: ChangeLog
  url: https://github.com/mistsys/mist_openapi/blob/master/CHANGELOG.md
- group: docs
  title: Mist Regional Clouds
  type: Documentation
  url: https://www.juniper.net/documentation/us/en/software/mist/api/http/getting-started/regions
created: '2026-05-25T00:00:00.000Z'
description: Juniper Mist AI is the AI-driven enterprise networking platform that powers Juniper Networks' AI-Native Networking portfolio. Acquired by Juniper Networks in 2019, Mist pioneered cloud-native, microservices Wi-Fi and extended its AIOps approach across Wired Assurance (EX/QFX switches), WAN Assurance (SSR/SRX gateways), and Access Assurance (cloud NAC). The platform is anchored by Marvis — a conversational virtual network assistant — and the Mist Cloud API, an OpenAPI 3.1 surface of 736 paths and 2832 schemas served across 13 regional clouds (Global, EMEA, APAC, Federal). Real-time event flow ships over WebSocket subscriptions and outbound Webhooks; infrastructure-as-code is supported by an official Terraform provider; and indoor location is delivered through Virtual BLE with native iOS and Android SDKs.
features:
- AI-driven Wi-Fi Assurance with user-experience SLEs (Service Level Expectations) and proactive root-cause analysis
- AI-driven Wired Assurance for EX-series and QFX switches with port-level telemetry and SLEs
- AI-driven WAN Assurance for SSR and SRX-series Session Smart Routers with application-aware SLA monitoring
- Marvis Virtual Network Assistant — conversational AIOps with natural language queries and Marvis Actions
- Mist Access Assurance — cloud-delivered NAC with granular identity fingerprinting and zero-trust policy
- Premium Analytics — long-term retention dashboards across wireless, wired, and WAN with custom reports
- Mist Edge — on-premises tunnel terminator for L2/L3 roaming, RadSec proxy, and PoC handoff
- Indoor Location Services — Virtual Bluetooth LE (vBLE), zones, asset tracking, way-finding via mobile SDKs
- Microservices cloud-native architecture across 13 regional clouds (Global x5, EMEA x4, APAC x3, Federal)
- REST API with 736 paths and 2832 schemas covering the full configuration and telemetry surface
- WebSocket channels for real-time event streaming — device events, location, presence, RSSI, Marvis
- Outbound Webhooks with per-topic configuration (alarms, audits, device events, clients, zone enter/exit, occupancy)
- Per-Organization and per-User API tokens with optional 2FA and SSO (SAML 2.0, OAuth2)
- MSP (Managed Service Provider) tier for multi-org administration with logos, branding, and per-org licensing
- Org Groups for grouping organizations under common policies
- Org and Site templates — AP templates, RF templates, switch templates, gateway templates, alarm templates
- PSK Portals — pre-shared key self-service and admin lifecycle management
- PCAP cloud capture and AI-driven dynamic packet capture
- Marvis Actions for automated remediation recommendations
- Native integrations with Microsoft Intune, Jamf, Apple SSO, Google Workspace, Okta, Azure AD, ServiceNow
- Terraform provider (Juniper/mist) and reusable Terraform modules for IaC-driven network operations
- Mobile SDKs (iOS and Android) for indoor wayfinding and vBLE-based location applications
- Postman collection and OpenAPI 3.1 specification published in github.com/mistsys/mist_openapi
- Audit logs and webhook-based event streams for SIEM/SOAR integration
- Sky ATP (Secintel) profiles for Org and Site threat-intelligence enforcement
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mist-ai.png
json_schemas:
- name: aamw_profile
  property_count: 10
  slug: mist-ai-aamw-profile
- name: account_cradlepoint_config
  property_count: 5
  slug: mist-ai-account-cradlepoint-config
- name: account_jse_config
  property_count: 3
  slug: mist-ai-account-jse-config
- name: account_juniper_config
  property_count: 2
  slug: mist-ai-account-juniper-config
- name: account_juniper_info
  property_count: 1
  slug: mist-ai-account-juniper-info
- name: account_oauth_add
  property_count: 0
  slug: mist-ai-account-oauth-add
- name: account_oauth_config
  property_count: 3
  slug: mist-ai-account-oauth-config
- name: account_skyatp_config
  property_count: 4
  slug: mist-ai-account-skyatp-config
- name: account_skyatp_data
  property_count: 3
  slug: mist-ai-account-skyatp-data
- name: account_zscaler_config
  property_count: 4
  slug: mist-ai-account-zscaler-config
- name: admin_invite
  property_count: 18
  slug: mist-ai-admin-invite
- name: admin
  property_count: 19
  slug: mist-ai-admin
- name: alarm_ack
  property_count: 2
  slug: mist-ai-alarm-ack
- name: alarm_template
  property_count: 7
  slug: mist-ai-alarm-template
- name: alarms
  property_count: 2
  slug: mist-ai-alarms
- name: ap_import_json
  property_count: 0
  slug: mist-ai-ap-import-json
- name: ap_template
  property_count: 8
  slug: mist-ai-ap-template
- name: asset_filter
  property_count: 17
  slug: mist-ai-asset-filter
- name: asset
  property_count: 10
  slug: mist-ai-asset
- name: assets_import_file
  property_count: 1
  slug: mist-ai-assets-import-file
- name: assets_import_json
  property_count: 0
  slug: mist-ai-assets-import-json
- name: assets
  property_count: 0
  slug: mist-ai-assets
- name: auto_map_assignment_request
  property_count: 1
  slug: mist-ai-auto-map-assignment-request
- name: auto_map_assignment
  property_count: 2
  slug: mist-ai-auto-map-assignment
- name: auto_orient
  property_count: 4
  slug: mist-ai-auto-orient
- name: auto_placement
  property_count: 4
  slug: mist-ai-auto-placement
- name: autoplacement_localization_selector
  property_count: 2
  slug: mist-ai-autoplacement-localization-selector
- name: avprofile
  property_count: 11
  slug: mist-ai-avprofile
- name: beacon
  property_count: 19
  slug: mist-ai-beacon
- name: binary_stream
  property_count: 1
  slug: mist-ai-binary-stream
- name: capture_org
  property_count: 0
  slug: mist-ai-capture-org
- name: capture_site
  property_count: 0
  slug: mist-ai-capture-site
- name: claim_codes
  property_count: 0
  slug: mist-ai-claim-codes
- name: client_cert_serial_numbers
  property_count: 1
  slug: mist-ai-client-cert-serial-numbers
- name: code_string
  property_count: 1
  slug: mist-ai-code-string
- name: days_number
  property_count: 1
  slug: mist-ai-days-number
- name: device_id_string
  property_count: 1
  slug: mist-ai-device-id-string
- name: device_iot_config
  property_count: 0
  slug: mist-ai-device-iot-config
- name: device_upgrade
  property_count: 5
  slug: mist-ai-device-upgrade
- name: deviceprofile
  property_count: 0
  slug: mist-ai-deviceprofile
- name: devices_gbp_tag
  property_count: 2
  slug: mist-ai-devices-gbp-tag
- name: email_string
  property_count: 1
  slug: mist-ai-email-string
- name: evpn_topology
  property_count: 11
  slug: mist-ai-evpn-topology
- name: flow_capture_request
  property_count: 7
  slug: mist-ai-flow-capture-request
- name: gateway_cluster
  property_count: 1
  slug: mist-ai-gateway-cluster
- name: gateway_template
  property_count: 32
  slug: mist-ai-gateway-template
- name: guest_org
  property_count: 20
  slug: mist-ai-guest-org
- name: guest
  property_count: 18
  slug: mist-ai-guest
- name: ha_cluster_config
  property_count: 5
  slug: mist-ai-ha-cluster-config
- name: ha_cluster_delete
  property_count: 1
  slug: mist-ai-ha-cluster-delete
- name: idp_profile
  property_count: 7
  slug: mist-ai-idp-profile
- name: image_import
  property_count: 2
  slug: mist-ai-image-import
- name: installer_provision_device
  property_count: 12
  slug: mist-ai-installer-provision-device
- name: installer_site
  property_count: 8
  slug: mist-ai-installer-site
- name: inventory_update
  property_count: 8
  slug: mist-ai-inventory-update
- name: local_port_config
  property_count: 0
  slug: mist-ai-local-port-config
- name: login
  property_count: 3
  slug: mist-ai-login
- name: mac_addresses
  property_count: 1
  slug: mist-ai-mac-addresses
- name: map_org_import_file
  property_count: 4
  slug: mist-ai-map-org-import-file
- name: map
  property_count: 31
  slug: mist-ai-map
- name: map_site_import_file
  property_count: 4
  slug: mist-ai-map-site-import-file
- name: map_site_replace_file
  property_count: 2
  slug: mist-ai-map-site-replace-file
- name: mapstack
  property_count: 1
  slug: mist-ai-mapstack
- name: marvis_client
  property_count: 7
  slug: mist-ai-marvis-client
- name: mist_device
  property_count: 0
  slug: mist-ai-mist-device
- name: ml_overwrite
  property_count: 0
  slug: mist-ai-ml-overwrite
- name: msp_license_action
  property_count: 6
  slug: mist-ai-msp-license-action
- name: msp_logo
  property_count: 1
  slug: mist-ai-msp-logo
- name: msp_org_change
  property_count: 2
  slug: mist-ai-msp-org-change
- name: msp
  property_count: 8
  slug: mist-ai-msp
- name: mxcluster
  property_count: 21
  slug: mist-ai-mxcluster
- name: mxedge
  property_count: 29
  slug: mist-ai-mxedge
- name: mxedge_upgrade_multi
  property_count: 9
  slug: mist-ai-mxedge-upgrade-multi
- name: mxedges_assign
  property_count: 2
  slug: mist-ai-mxedges-assign
- name: mxedges_unassign
  property_count: 1
  slug: mist-ai-mxedges-unassign
- name: mxtunnel
  property_count: 16
  slug: mist-ai-mxtunnel
- name: nac_client_coa
  property_count: 1
  slug: mist-ai-nac-client-coa
- name: nac_portal
  property_count: 21
  slug: mist-ai-nac-portal
- name: nac_portal_template
  property_count: 4
  slug: mist-ai-nac-portal-template
- name: nac_rule
  property_count: 12
  slug: mist-ai-nac-rule
- name: nac_tag
  property_count: 19
  slug: mist-ai-nac-tag
- name: name_string
  property_count: 1
  slug: mist-ai-name-string
- name: network
  property_count: 18
  slug: mist-ai-network
- name: network_template
  property_count: 30
  slug: mist-ai-network-template
- name: note_string
  property_count: 1
  slug: mist-ai-note-string
- name: notes_string
  property_count: 1
  slug: mist-ai-notes-string
- name: oauth_authorize_grant
  property_count: 4
  slug: mist-ai-oauth-authorize-grant
- name: org_apitoken
  property_count: 9
  slug: mist-ai-org-apitoken
- name: org_crl_import_file
  property_count: 2
  slug: mist-ai-org-crl-import-file
- name: org_license_action
  property_count: 6
  slug: mist-ai-org-license-action
- name: org
  property_count: 11
  slug: mist-ai-org
- name: org_service_policy
  property_count: 17
  slug: mist-ai-org-service-policy
- name: org_setting_scep
  property_count: 3
  slug: mist-ai-org-setting-scep
- name: org_setting
  property_count: 52
  slug: mist-ai-org-setting
- name: org_ui_settings
  property_count: 11
  slug: mist-ai-org-ui-settings
- name: orggroup
  property_count: 6
  slug: mist-ai-orggroup
- name: other_device_update_multi
  property_count: 3
  slug: mist-ai-other-device-update-multi
- name: other_device_update
  property_count: 2
  slug: mist-ai-other-device-update
- name: pcap_bucket
  property_count: 1
  slug: mist-ai-pcap-bucket
- name: pcap_bucket_verify
  property_count: 2
  slug: mist-ai-pcap-bucket-verify
- name: psk_id_list
  property_count: 1
  slug: mist-ai-psk-id-list
- name: psk_portal_image
  property_count: 2
  slug: mist-ai-psk-portal-image
- name: psk_portal
  property_count: 25
  slug: mist-ai-psk-portal
- name: psk_portal_template
  property_count: 1
  slug: mist-ai-psk-portal-template
- name: psk
  property_count: 23
  slug: mist-ai-psk
- name: psks_import_file
  property_count: 1
  slug: mist-ai-psks-import-file
- name: psks
  property_count: 0
  slug: mist-ai-psks
- name: recover
  property_count: 3
  slug: mist-ai-recover
- name: replace_device
  property_count: 5
  slug: mist-ai-replace-device
- name: rf_diag
  property_count: 5
  slug: mist-ai-rf-diag
- name: rf_template
  property_count: 17
  slug: mist-ai-rf-template
- name: rssi_zone
  property_count: 8
  slug: mist-ai-rssi-zone
- name: rssi_zones
  property_count: 0
  slug: mist-ai-rssi-zones
- name: sdk_invite_sms
  property_count: 1
  slug: mist-ai-sdk-invite-sms
- name: sdkinvite
  property_count: 10
  slug: mist-ai-sdkinvite
- name: sdkstats_wireless_client
  property_count: 10
  slug: mist-ai-sdkstats-wireless-client
- name: sdktemplate
  property_count: 13
  slug: mist-ai-sdktemplate
- name: secintel_profile
  property_count: 2
  slug: mist-ai-secintel-profile
- name: secpolicy
  property_count: 7
  slug: mist-ai-secpolicy
- name: service
  property_count: 27
  slug: mist-ai-service
- name: site
  property_count: 20
  slug: mist-ai-site
- name: site_setting
  property_count: 101
  slug: mist-ai-site-setting
- name: site_template
  property_count: 3
  slug: mist-ai-site-template
- name: sitegroup
  property_count: 6
  slug: mist-ai-sitegroup
- name: skyatp_list
  property_count: 2
  slug: mist-ai-skyatp-list
- name: sle_threshold
  property_count: 7
  slug: mist-ai-sle-threshold
- name: spectrum_analysis
  property_count: 5
  slug: mist-ai-spectrum-analysis
- name: sso_delete_admins_response
  property_count: 2
  slug: mist-ai-sso-delete-admins-response
- name: sso_delete_admins
  property_count: 1
  slug: mist-ai-sso-delete-admins
- name: sso_role_msp
  property_count: 8
  slug: mist-ai-sso-role-msp
- name: sso_role_org
  property_count: 8
  slug: mist-ai-sso-role-org
- name: sso
  property_count: 46
  slug: mist-ai-sso
- name: ssr_upgrade_multi
  property_count: 6
  slug: mist-ai-ssr-upgrade-multi
- name: ssr_upgrade
  property_count: 4
  slug: mist-ai-ssr-upgrade
- name: stats_assets
  property_count: 0
  slug: mist-ai-stats-assets
- name: stats_beacons
  property_count: 0
  slug: mist-ai-stats-beacons
- name: stats_sdkclients
  property_count: 0
  slug: mist-ai-stats-sdkclients
- name: stats_site
  property_count: 33
  slug: mist-ai-stats-site
- name: stats_unconnected_clients
  property_count: 0
  slug: mist-ai-stats-unconnected-clients
- name: stats_wireless_clients
  property_count: 0
  slug: mist-ai-stats-wireless-clients
- name: strings
  property_count: 0
  slug: mist-ai-strings
- name: suppressed_alarm
  property_count: 4
  slug: mist-ai-suppressed-alarm
- name: synthetictest_device
  property_count: 16
  slug: mist-ai-synthetictest-device
- name: synthetictest_radius_server
  property_count: 3
  slug: mist-ai-synthetictest-radius-server
- name: synthetictest
  property_count: 1
  slug: mist-ai-synthetictest
- name: template
  property_count: 9
  slug: mist-ai-template
- name: test_sms_global
  property_count: 3
  slug: mist-ai-test-sms-global
- name: test_telstra
  property_count: 3
  slug: mist-ai-test-telstra
- name: test_twilio
  property_count: 4
  slug: mist-ai-test-twilio
- name: ticket_comment_import_file
  property_count: 2
  slug: mist-ai-ticket-comment-import-file
- name: ticket_comment
  property_count: 5
  slug: mist-ai-ticket-comment
- name: ticket
  property_count: 10
  slug: mist-ai-ticket
- name: ticket_upload_attachments_file
  property_count: 1
  slug: mist-ai-ticket-upload-attachments-file
- name: two_factor_code
  property_count: 1
  slug: mist-ai-two-factor-code
- name: two_factor_string
  property_count: 1
  slug: mist-ai-two-factor-string
- name: ui_settings
  property_count: 16
  slug: mist-ai-ui-settings
- name: upgrade_bios_multi
  property_count: 4
  slug: mist-ai-upgrade-bios-multi
- name: upgrade_bios
  property_count: 2
  slug: mist-ai-upgrade-bios
- name: upgrade_fpga_multi
  property_count: 4
  slug: mist-ai-upgrade-fpga-multi
- name: upgrade_org_devices
  property_count: 24
  slug: mist-ai-upgrade-org-devices
- name: upgrade_site_devices
  property_count: 21
  slug: mist-ai-upgrade-site-devices
- name: use_auto_ap_values
  property_count: 3
  slug: mist-ai-use-auto-ap-values
- name: user_apitoken
  property_count: 5
  slug: mist-ai-user-apitoken
- name: user_mac
  property_count: 7
  slug: mist-ai-user-mac
- name: usermacs_id
  property_count: 1
  slug: mist-ai-usermacs-id
- name: username_password
  property_count: 2
  slug: mist-ai-username-password
- name: utils_add_gbp_tag
  property_count: 0
  slug: mist-ai-utils-add-gbp-tag
- name: utils_clear_arp
  property_count: 5
  slug: mist-ai-utils-clear-arp
- name: utils_clear_bgp
  property_count: 4
  slug: mist-ai-utils-clear-bgp
- name: utils_clear_session
  property_count: 3
  slug: mist-ai-utils-clear-session
- name: utils_ping
  property_count: 7
  slug: mist-ai-utils-ping
- name: utils_release_dhcp_leases
  property_count: 4
  slug: mist-ai-utils-release-dhcp-leases
- name: utils_remove_gbp_tag
  property_count: 0
  slug: mist-ai-utils-remove-gbp-tag
- name: utils_reset_radio_config
  property_count: 2
  slug: mist-ai-utils-reset-radio-config
- name: utils_rrm_optimize
  property_count: 3
  slug: mist-ai-utils-rrm-optimize
- name: utils_send_ble_beacon
  property_count: 5
  slug: mist-ai-utils-send-ble-beacon
- name: utils_service_ping
  property_count: 6
  slug: mist-ai-utils-service-ping
- name: utils_show_arp
  property_count: 6
  slug: mist-ai-utils-show-arp
- name: utils_show_dot1x
  property_count: 3
  slug: mist-ai-utils-show-dot1x
- name: utils_show_evpn_database
  property_count: 4
  slug: mist-ai-utils-show-evpn-database
- name: utils_show_forwarding_table
  property_count: 8
  slug: mist-ai-utils-show-forwarding-table
- name: utils_show_ospf_neighbors
  property_count: 4
  slug: mist-ai-utils-show-ospf-neighbors
- name: utils_show_route
  property_count: 8
  slug: mist-ai-utils-show-route
- name: utils_traceroute
  property_count: 8
  slug: mist-ai-utils-traceroute
- name: utils_tunterm_bounce_port
  property_count: 2
  slug: mist-ai-utils-tunterm-bounce-port
- name: utils_zeroize_fips
  property_count: 1
  slug: mist-ai-utils-zeroize-fips
- name: utils_zigbee_join
  property_count: 1
  slug: mist-ai-utils-zigbee-join
- name: utils_zigbee_kick
  property_count: 1
  slug: mist-ai-utils-zigbee-kick
- name: vbeacon
  property_count: 18
  slug: mist-ai-vbeacon
- name: vc_port
  property_count: 1
  slug: mist-ai-vc-port
- name: virtual_chassis_config
  property_count: 3
  slug: mist-ai-virtual-chassis-config
- name: virtual_chassis_port
  property_count: 2
  slug: mist-ai-virtual-chassis-port
- name: virtual_chassis_update
  property_count: 5
  slug: mist-ai-virtual-chassis-update
- name: vpn
  property_count: 8
  slug: mist-ai-vpn
- name: wayfinding_import_json
  property_count: 0
  slug: mist-ai-wayfinding-import-json
- name: webhook
  property_count: 24
  slug: mist-ai-webhook
- name: wlan_portal_template
  property_count: 1
  slug: mist-ai-wlan-portal-template
- name: wlan
  property_count: 105
  slug: mist-ai-wlan
- name: wxlan_rule
  property_count: 16
  slug: mist-ai-wxlan-rule
- name: wxlan_tag
  property_count: 18
  slug: mist-ai-wxlan-tag
- name: wxlan_tunnel
  property_count: 21
  slug: mist-ai-wxlan-tunnel
- name: zone
  property_count: 9
  slug: mist-ai-zone
jsonld:
- class_count: 120
  name: Mist Ai Context
  property_count: 355
  slug: mist-ai-context
layout: provider
modified: '2026-05-25'
name: Juniper Mist AI
nav: Providers
network: true
overview: 'Juniper Mist AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 223 APIs, including Admins API, Admins Login API, Admins Login - OAuth2 API, and 220 more. Tagged areas include Artificial Intelligence, AIOps, Networking, Wi-Fi, and Wireless LAN.


  The Juniper Mist AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Juniper Mist AI''s developer surface includes changelog, API reference, authentication, developer portal, documentation, getting-started guide, support, and 45 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Juniper Mist AI API Rules
  rule_count: 70
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 16
  slug: mist-ai-rules
scopes:
- name: Juniper Mist AI Scopes
  scope_count: 0
  slug: mist-ai-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 51.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: base
      contribution: -5.19
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 51.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.26
  coverage:
    artifact_dirs: 36
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 80.4
    developer_ergonomics: 73.8
    discoverability: 57.1
    operational_transparency: 40.5
  open_source:
    applies: true
    score: 0.0
  previous_composite: 51.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 221
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/mist-ai/mist-ai-2026-06-20T185612.png
security:
- kind: authentication
  name: Juniper Mist AI Authentication
  slug: mist-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Juniper Mist AI Domain Security
  slug: mist-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: mist-ai-create-and-send-sdkinvite
  slug: mist-ai-create-and-send-sdkinvite
  url: https://artifacts.apis.io/mist-ai/skills/mist-ai-create-and-send-sdkinvite.md
- name: mist-ai-setup-and-sync-cradlepoint-connection
  slug: mist-ai-setup-and-sync-cradlepoint-connection
  url: https://artifacts.apis.io/mist-ai/skills/mist-ai-setup-and-sync-cradlepoint-connection.md
- name: mist-ai-setup-skyatp-integration
  slug: mist-ai-setup-skyatp-integration
  url: https://artifacts.apis.io/mist-ai/skills/mist-ai-setup-skyatp-integration.md
- name: mist-ai-update-self-email
  slug: mist-ai-update-self-email
  url: https://artifacts.apis.io/mist-ai/skills/mist-ai-update-self-email.md
slug: mist-ai
tags:
- Artificial Intelligence
- AIOps
- Networking
- Wi-Fi
- Wireless LAN
- WAN
- SD-WAN
- Wired
- LAN
- Access Points
- Switches
- Router
- Marvis
- NAC
- Access Assurance
- Location Services
- Bluetooth LE
- Indoor Location
- Cloud Networking
- Microservices
- Enterprise Networking
- AI Native Networking
website: https://www.juniper.net/
---
