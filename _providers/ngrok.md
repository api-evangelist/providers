---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 79
  human_in_the_loop: 1
  name: ngrok Agentic Access
  operation_count: 134
  slug: ngrok-agentic-access
  summary_line: 134 operations · 79 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Abuse Reports allow you to submit reports of abusive endpoints.
  name: ngrok Abuse Reports API
  phrasing_intents:
  - id: createAbuseReport
    intent: Report abusive URLs
    question: How do I report a phishing site or malware hosted on my ngrok tunnel?
  - id: getAbuseReport
    intent: Check an abuse report's status
    question: Has my abuse report been reviewed yet?
  phrasing_ops: 2
  slug: ngrok-abuse-reports-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Agent Ingresses are the addresses ngrok agents connect to.
  name: ngrok Agent Ingresses API
  phrasing_intents:
  - id: createAgentIngress
    intent: Create an agent ingress
    question: How do I expose a local server through an agent ingress?
  - id: listAgentIngresses
    intent: List agent ingresses
    question: Which agent ingresses have I set up?
  - id: getAgentIngress
    intent: Get an agent ingress
    question: What are the details of one agent ingress?
  - id: updateAgentIngress
    intent: Update an agent ingress
    question: Can I change the description of an existing agent ingress?
  - id: deleteAgentIngress
    intent: Delete an agent ingress
    question: How do I remove an agent ingress?
  phrasing_ops: 5
  slug: ngrok-agent-ingresses-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: API Keys are used to authenticate to the ngrok API.
  name: ngrok API Keys API
  phrasing_intents:
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my account?
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys exist on my ngrok account?
  - id: getApiKey
    intent: Get an API key
    question: What are the details of one API key?
  - id: updateApiKey
    intent: Update an API key
    question: Can I change the description of an existing API key?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer need?
  phrasing_ops: 5
  slug: ngrok-api-keys-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Backends define how traffic is handled, including tunnel group, weighted, failover, HTTP response, and static address backends.
  name: ngrok Backends API
  phrasing_intents:
  - id: createTunnelGroupBackend
    intent: Create a tunnel group backend
    question: How do I group several backends under one tunnel group?
  - id: listTunnelGroupBackends
    intent: List tunnel group backends
    question: Which backends are grouped together for tunnel routing?
  - id: getTunnelGroupBackend
    intent: Get a tunnel group backend
    question: What labels and metadata does a tunnel group backend have?
  - id: updateTunnelGroupBackend
    intent: Update a tunnel group backend
    question: Can I change the labels on an existing tunnel group backend?
  - id: deleteTunnelGroupBackend
    intent: Delete a tunnel group backend
    question: How do I remove a tunnel group backend?
  - id: createWeightedBackend
    intent: Create a weighted backend
    question: How do I balance traffic across backends with different weights?
  - id: listWeightedBackends
    intent: List weighted backends
    question: Which backends are weighted for load balancing?
  - id: getWeightedBackend
    intent: Get a weighted backend
    question: What weights does a weighted backend assign to its backends?
  phrasing_ops: 25
  slug: ngrok-backends-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Certificate Authorities are x509 certificates used for mutual TLS authentication.
  name: ngrok Certificate Authorities API
  phrasing_intents:
  - id: createCertificateAuthority
    intent: Upload a certificate authority
    question: How do I upload a CA certificate so I can trust its certificates?
  - id: listCertificateAuthorities
    intent: List certificate authorities
    question: Which certificate authorities are uploaded to my account?
  - id: getCertificateAuthority
    intent: Get a certificate authority
    question: What details are stored for one certificate authority?
  - id: updateCertificateAuthority
    intent: Update a certificate authority
    question: Can I change the description or metadata of an existing CA?
  - id: deleteCertificateAuthority
    intent: Delete a certificate authority
    question: How do I remove a certificate authority I no longer trust?
  phrasing_ops: 5
  slug: ngrok-certificate-authorities-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Tunnel Credentials are authtokens used to start ngrok tunnels.
  name: ngrok Credentials API
  phrasing_intents:
  - id: createCredential
    intent: Create a tunnel authtoken credential
    question: How do I create a new credential to restrict access to my tunnels?
  - id: listCredentials
    intent: List tunnel authtoken credentials
    question: Which tunnel authtoken credentials exist on my account?
  - id: getCredential
    intent: Get a tunnel authtoken credential
    question: What are the details of one tunnel credential?
  - id: updateCredential
    intent: Update a tunnel authtoken credential
    question: Can I change the ACL on an existing credential?
  - id: deleteCredential
    intent: Delete a tunnel authtoken credential
    question: How do I revoke a credential I no longer need?
  phrasing_ops: 5
  slug: ngrok-credentials-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: HTTPS Edges define HTTPS endpoints with routes and modules.
  name: ngrok Edges HTTPS API
  phrasing_intents:
  - id: createHttpsEdge
    intent: Create an HTTPS edge
    question: How do I expose a web server behind a firewall over HTTPS?
  - id: listHttpsEdges
    intent: List HTTPS edges
    question: Which HTTPS edges are configured on my account?
  - id: getHttpsEdge
    intent: Get an HTTPS edge
    question: What hostports does a specific HTTPS edge serve?
  - id: updateHttpsEdge
    intent: Update an HTTPS edge
    question: Can I change the hostports of an existing HTTPS edge?
  - id: deleteHttpsEdge
    intent: Delete an HTTPS edge
    question: How do I remove an HTTPS edge I no longer need?
  phrasing_ops: 5
  slug: ngrok-edges-https-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: TCP Edges define TCP endpoints for non-HTTP protocols.
  name: ngrok Edges TCP API
  phrasing_intents:
  - id: createTcpEdge
    intent: Create a TCP edge
    question: How do I expose a TCP service behind a TCP edge?
  - id: listTcpEdges
    intent: List TCP edges
    question: Which TCP edges are running on my account?
  - id: getTcpEdge
    intent: Get a TCP edge
    question: What hostports does a given TCP edge listen on?
  - id: updateTcpEdge
    intent: Update a TCP edge
    question: Can I change the hostports of an existing TCP edge?
  - id: deleteTcpEdge
    intent: Delete a TCP edge
    question: How do I stop and remove a TCP edge?
  phrasing_ops: 5
  slug: ngrok-edges-tcp-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: TLS Edges define TLS endpoints with TLS termination and mutual TLS.
  name: ngrok Edges TLS API
  phrasing_intents:
  - id: createTlsEdge
    intent: Create a TLS edge
    question: How do I route TLS traffic to my backend over a custom domain?
  - id: listTlsEdges
    intent: List TLS edges
    question: Which TLS edges are configured on my account?
  - id: getTlsEdge
    intent: Get a TLS edge
    question: What hostports and backend does a TLS edge use?
  - id: updateTlsEdge
    intent: Update a TLS edge
    question: Can I change the hostports of an existing TLS edge?
  - id: deleteTlsEdge
    intent: Delete a TLS edge
    question: How do I remove a TLS edge?
  phrasing_ops: 5
  slug: ngrok-edges-tls-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Endpoints represent the public URLs of active tunnels and edges.
  name: ngrok Endpoints API
  phrasing_intents:
  - id: createEndpoint
    intent: Create an endpoint
    question: How do I create a new tunnel to my local server?
  - id: listEndpoints
    intent: List active endpoints
    question: Which tunnels are currently active on my account?
  - id: getEndpoint
    intent: Get an endpoint's details
    question: What URL and bindings does a specific endpoint have?
  - id: updateEndpoint
    intent: Update an endpoint
    question: Can I change the URL or traffic policy of an existing endpoint?
  - id: deleteEndpoint
    intent: Delete an endpoint
    question: How do I stop and remove a tunnel?
  phrasing_ops: 5
  slug: ngrok-endpoints-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Event Destinations define where event data is sent.
  name: ngrok Event Destinations API
  phrasing_intents:
  - id: createEventDestination
    intent: Create an event destination
    question: How do I send my ngrok events to a webhook or another target?
  - id: listEventDestinations
    intent: List event destinations
    question: Which destinations are my ngrok events delivered to?
  - id: getEventDestination
    intent: Get an event destination
    question: What target and format does a specific event destination use?
  - id: updateEventDestination
    intent: Update an event destination
    question: Can I change the target of an existing event destination?
  - id: deleteEventDestination
    intent: Delete an event destination
    question: How do I stop sending events to a destination I no longer use?
  phrasing_ops: 5
  slug: ngrok-event-destinations-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Event Subscriptions define which events trigger notifications.
  name: ngrok Event Subscriptions API
  phrasing_intents:
  - id: createEventSubscription
    intent: Subscribe destinations to events
    question: How do I send events to a webhook or another destination?
  - id: listEventSubscriptions
    intent: List event subscriptions
    question: Which destinations are receiving events for my account?
  - id: getEventSubscription
    intent: Get an event subscription
    question: What sources and destinations does a given subscription use?
  - id: updateEventSubscription
    intent: Change an event subscription
    question: Can I change which sources a subscription listens to?
  - id: deleteEventSubscription
    intent: Delete an event subscription
    question: How do I stop events going to a destination?
  phrasing_ops: 5
  slug: ngrok-event-subscriptions-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: IP Policies contain rules to allow or deny traffic from IP ranges.
  name: ngrok IP Policies API
  phrasing_intents:
  - id: createIpPolicy
    intent: Create an IP policy
    question: How do I restrict which IP ranges can reach my tunnels?
  - id: listIpPolicies
    intent: List IP policies
    question: Which IP policies are defined on my account?
  - id: getIpPolicy
    intent: Get an IP policy
    question: What rules does a specific IP policy contain?
  - id: updateIpPolicy
    intent: Update an IP policy
    question: Can I change the description of an existing IP policy?
  - id: deleteIpPolicy
    intent: Delete an IP policy
    question: How do I remove an IP policy I no longer use?
  phrasing_ops: 5
  slug: ngrok-ip-policies-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: IP Policy Rules are CIDR-based allow/deny rules within an IP Policy.
  name: ngrok IP Policy Rules API
  phrasing_intents:
  - id: createIpPolicyRule
    intent: Add an IP policy rule
    question: How do I allow traffic from a CIDR range through an IP policy?
  - id: listIpPolicyRules
    intent: List IP policy rules
    question: Which IP policy rules are on my account?
  - id: getIpPolicyRule
    intent: Get an IP policy rule
    question: What CIDR and action does a given IP policy rule have?
  - id: updateIpPolicyRule
    intent: Update an IP policy rule
    question: Can I change the CIDR on an existing IP policy rule?
  - id: deleteIpPolicyRule
    intent: Delete an IP policy rule
    question: How do I remove an IP policy rule?
  phrasing_ops: 5
  slug: ngrok-ip-policy-rules-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: IP Restrictions apply IP Policies to specific ngrok resources.
  name: ngrok IP Restrictions API
  phrasing_intents:
  - id: createIpRestriction
    intent: Create an IP restriction
    question: How do I allow only certain IPs to access my ngrok dashboard?
  - id: listIpRestrictions
    intent: List IP restrictions
    question: Which IP restrictions are in place on my account?
  - id: getIpRestriction
    intent: Get an IP restriction
    question: What IP policies does a given IP restriction apply?
  - id: updateIpRestriction
    intent: Update an IP restriction
    question: Can I change the IP policies on an existing IP restriction?
  - id: deleteIpRestriction
    intent: Delete an IP restriction
    question: How do I remove an IP restriction I no longer need?
  phrasing_ops: 5
  slug: ngrok-ip-restrictions-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Reserved Addresses are static TCP addresses for TCP tunnels.
  name: ngrok Reserved Addresses API
  phrasing_intents:
  - id: createReservedAddr
    intent: Reserve a new address
    question: How do I reserve a new static IP address for my account?
  - id: listReservedAddrs
    intent: List my reserved addresses
    question: Which reserved addresses do I have on this account?
  - id: getReservedAddr
    intent: Get a reserved address
    question: What are the details of one reserved address?
  - id: updateReservedAddr
    intent: Update a reserved address
    question: Can I change the description of a reserved address?
  - id: deleteReservedAddr
    intent: Delete a reserved address
    question: How do I release a reserved address I no longer need?
  phrasing_ops: 5
  slug: ngrok-reserved-addresses-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Reserved Domains are custom hostnames for HTTP/HTTPS/TLS tunnels.
  name: ngrok Reserved Domains API
  phrasing_intents:
  - id: createReservedDomain
    intent: Reserve a custom domain
    question: How do I reserve a custom hostname for my tunnels?
  - id: listReservedDomains
    intent: List reserved custom domains
    question: Which custom domains have I reserved on my account?
  - id: getReservedDomain
    intent: Get a reserved domain
    question: What region and certificate is a reserved domain in?
  - id: updateReservedDomain
    intent: Update a reserved domain
    question: Can I change the certificate used by a reserved domain?
  - id: deleteReservedDomain
    intent: Delete a reserved domain
    question: How do I release a custom domain I no longer need?
  phrasing_ops: 5
  slug: ngrok-reserved-domains-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: SSH Certificate Authorities manage keys for signing SSH certificates.
  name: ngrok SSH Certificate Authorities API
  phrasing_intents:
  - id: createSshCertificateAuthority
    intent: Create an SSH certificate authority
    question: How do I create a new SSH certificate authority?
  - id: listSshCertificateAuthorities
    intent: List SSH certificate authorities
    question: Which SSH certificate authorities exist on my account?
  - id: getSshCertificateAuthority
    intent: Get an SSH certificate authority
    question: What are the details of one SSH certificate authority?
  - id: updateSshCertificateAuthority
    intent: Update an SSH certificate authority
    question: Can I change the description of an existing SSH certificate authority?
  - id: deleteSshCertificateAuthority
    intent: Delete an SSH certificate authority
    question: How do I delete an SSH certificate authority?
  phrasing_ops: 5
  slug: ngrok-ssh-certificate-authorities-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: SSH Credentials are public keys for authenticating SSH tunnel sessions.
  name: ngrok SSH Credentials API
  phrasing_intents:
  - id: createSshCredential
    intent: Create an SSH credential
    question: How do I generate a public key credential for SSH tunnel access?
  - id: listSshCredentials
    intent: List SSH credentials
    question: Which SSH credentials have I created for tunnel authentication?
  - id: getSshCredential
    intent: Get an SSH credential
    question: What ACL and metadata does a given SSH credential have?
  - id: updateSshCredential
    intent: Update an SSH credential
    question: Can I change the ACL on an existing SSH credential?
  - id: deleteSshCredential
    intent: Delete an SSH credential
    question: How do I revoke an SSH credential I no longer use?
  phrasing_ops: 5
  slug: ngrok-ssh-credentials-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: SSH Host Certificates authenticate ngrok tunnel servers to clients.
  name: ngrok SSH Host Certificates API
  phrasing_intents:
  - id: createSshHostCertificate
    intent: Create an SSH host certificate
    question: How do I issue a new SSH host certificate for my SSH certificate authority?
  - id: listSshHostCertificates
    intent: List SSH host certificates
    question: Which SSH host certificates exist on my account?
  - id: getSshHostCertificate
    intent: Get an SSH host certificate
    question: What principals and validity does a given SSH host certificate have?
  - id: updateSshHostCertificate
    intent: Update an SSH host certificate
    question: Can I change the description or metadata on an existing SSH host certificate?
  - id: deleteSshHostCertificate
    intent: Delete an SSH host certificate
    question: How do I revoke an SSH host certificate?
  phrasing_ops: 5
  slug: ngrok-ssh-host-certificates-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: SSH User Certificates authenticate users to ngrok SSH tunnel servers.
  name: ngrok SSH User Certificates API
  phrasing_intents:
  - id: createSshUserCertificate
    intent: Create an SSH user certificate
    question: How do I issue an SSH user certificate for a public key?
  - id: listSshUserCertificates
    intent: List SSH user certificates
    question: Which SSH user certificates exist on my account?
  - id: getSshUserCertificate
    intent: Get an SSH user certificate
    question: What principals and validity does a given SSH user certificate have?
  - id: updateSshUserCertificate
    intent: Update an SSH user certificate
    question: Can I change the description or metadata on an existing SSH user certificate?
  - id: deleteSshUserCertificate
    intent: Delete an SSH user certificate
    question: How do I revoke an SSH user certificate?
  phrasing_ops: 5
  slug: ngrok-ssh-user-certificates-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: TLS Certificates are x509 certificate/key pairs used to terminate TLS traffic.
  name: ngrok TLS Certificates API
  phrasing_intents:
  - id: createTlsCertificate
    intent: Upload a TLS certificate
    question: How do I upload my own TLS certificate for a custom domain?
  - id: listTlsCertificates
    intent: List TLS certificates
    question: Which TLS certificates have I uploaded to ngrok?
  - id: getTlsCertificate
    intent: Get a TLS certificate
    question: What certificate and key does a given TLS certificate ID hold?
  - id: updateTlsCertificate
    intent: Update a TLS certificate's metadata
    question: Can I change the description or metadata on an existing TLS certificate?
  - id: deleteTlsCertificate
    intent: Delete a TLS certificate
    question: How do I remove a TLS certificate I no longer need?
  phrasing_ops: 5
  slug: ngrok-tls-certificates-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Tunnel Sessions represent running ngrok agent connections.
  name: ngrok Tunnel Sessions API
  phrasing_intents:
  - id: listTunnelSessions
    intent: List online tunnel sessions
    question: Which tunnels are currently running on my account?
  - id: getTunnelSession
    intent: Get a tunnel session
    question: What are the details of one running tunnel session?
  - id: restartTunnelSession
    intent: Restart a tunnel session
    question: Can I restart a tunnel session remotely?
  - id: stopTunnelSession
    intent: Stop a tunnel session
    question: Can I stop a tunnel session without deleting it?
  - id: updateTunnelSessionAgent
    intent: Update a tunnel session agent
    question: Can I upgrade the agent of a tunnel session to a specific version?
  phrasing_ops: 5
  slug: ngrok-tunnel-sessions-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Tunnels represent individual tunnels within a tunnel session.
  name: ngrok Tunnels API
  phrasing_intents:
  - id: listTunnels
    intent: List my online tunnels
    question: Which tunnels are currently running on my account?
  - id: getTunnel
    intent: Get a tunnel's details
    question: What are the details of one of my tunnels?
  phrasing_ops: 2
  slug: ngrok-tunnels-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The AgentIngresses API from ngrok, for agentingresses.
  name: ngrok Agent Ingresses API
  slug: ngrok-agentingresses-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The ApplicationSessions API from ngrok, for applicationsessions.
  name: ngrok Application Sessions API
  slug: ngrok-applicationsessions-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The ApplicationUsers API from ngrok, for applicationusers.
  name: ngrok Application Users API
  slug: ngrok-applicationusers-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The BotUsers API from ngrok, for botusers.
  name: ngrok Bot Users API
  slug: ngrok-botusers-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The CertificateAuthorities API from ngrok, for certificateauthorities.
  name: ngrok Certificate Authorities API
  slug: ngrok-certificateauthorities-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgeRouteBackendModule API from ngrok, for edgeroutebackendmodule.
  name: ngrok Edge Route Backend Module API
  slug: ngrok-edgeroutebackendmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgeRouteCircuitBreakerModule API from ngrok, for edgeroutecircuitbreakermodule.
  name: ngrok Edge Route Circuit Breaker Module API
  slug: ngrok-edgeroutecircuitbreakermodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgeRouteCompressionModule API from ngrok, for edgeroutecompressionmodule.
  name: ngrok Edge Route Compression Module API
  slug: ngrok-edgeroutecompressionmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgeRouteIPRestrictionModule API from ngrok, for edgerouteiprestrictionmodule.
  name: ngrok Edge Route IP Restriction Module API
  slug: ngrok-edgerouteiprestrictionmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgeRouteOAuthModule API from ngrok, for edgerouteoauthmodule.
  name: ngrok Edge Route O Auth Module API
  slug: ngrok-edgerouteoauthmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgeRouteOIDCModule API from ngrok, for edgerouteoidcmodule.
  name: ngrok Edge Route OIDC Module API
  slug: ngrok-edgerouteoidcmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgeRouteRequestHeadersModule API from ngrok, for edgerouterequestheadersmodule.
  name: ngrok Edge Route Request Headers Module API
  slug: ngrok-edgerouterequestheadersmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgeRouteResponseHeadersModule API from ngrok, for edgerouteresponseheadersmodule.
  name: ngrok Edge Route Response Headers Module API
  slug: ngrok-edgerouteresponseheadersmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgeRouteSAMLModule API from ngrok, for edgeroutesamlmodule.
  name: ngrok Edge Route SAML Module API
  slug: ngrok-edgeroutesamlmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgeRouteTrafficPolicyModule API from ngrok, for edgeroutetrafficpolicymodule.
  name: ngrok Edge Route Traffic Policy Module API
  slug: ngrok-edgeroutetrafficpolicymodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgeRouteUserAgentFilterModule API from ngrok, for edgerouteuseragentfiltermodule.
  name: ngrok Edge Route User Agent Filter Module API
  slug: ngrok-edgerouteuseragentfiltermodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgeRouteWebhookVerificationModule API from ngrok, for edgeroutewebhookverificationmodule.
  name: ngrok Edge Route Webhook Verification Module API
  slug: ngrok-edgeroutewebhookverificationmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgeRouteWebsocketTCPConverterModule API from ngrok, for edgeroutewebsockettcpconvertermodule.
  name: ngrok Edge Route Websocket TCP Converter Module API
  slug: ngrok-edgeroutewebsockettcpconvertermodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgesHTTPS API from ngrok, for edgeshttps.
  name: ngrok Edges HTTPS API
  slug: ngrok-edgeshttps-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgesHTTPSRoutes API from ngrok, for edgeshttpsroutes.
  name: ngrok Edges HTTPS Routes API
  slug: ngrok-edgeshttpsroutes-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgesTCP API from ngrok, for edgestcp.
  name: ngrok Edges TCP API
  slug: ngrok-edgestcp-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EdgesTLS API from ngrok, for edgestls.
  name: ngrok Edges TLS API
  slug: ngrok-edgestls-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The EventDestinations API from ngrok, for eventdestinations.
  name: ngrok Event Destinations API
  slug: ngrok-eventdestinations-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The FailoverBackends API from ngrok, for failoverbackends.
  name: ngrok Failover Backends API
  slug: ngrok-failoverbackends-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The HTTPResponseBackends API from ngrok, for httpresponsebackends.
  name: ngrok HTTP Response Backends API
  slug: ngrok-httpresponsebackends-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The HTTPSEdgeMutualTLSModule API from ngrok, for httpsedgemutualtlsmodule.
  name: ngrok HTTPS Edge Mutual TLS Module API
  slug: ngrok-httpsedgemutualtlsmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The HTTPSEdgeTLSTerminationModule API from ngrok, for httpsedgetlsterminationmodule.
  name: ngrok HTTPS Edge TLS Termination Module API
  slug: ngrok-httpsedgetlsterminationmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The IPPolicies API from ngrok, for ippolicies.
  name: ngrok IP Policies API
  slug: ngrok-ippolicies-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The IPPolicyRules API from ngrok, for ippolicyrules.
  name: ngrok IP Policy Rules API
  slug: ngrok-ippolicyrules-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The IPRestrictions API from ngrok, for iprestrictions.
  name: ngrok IP Restrictions API
  slug: ngrok-iprestrictions-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The ReservedAddrs API from ngrok, for reservedaddrs.
  name: ngrok Reserved Addrs API
  slug: ngrok-reservedaddrs-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The Secrets API from ngrok, for secrets.
  name: ngrok Secrets API
  slug: ngrok-secrets-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The ServiceUsers API from ngrok, for serviceusers.
  name: ngrok Service Users API
  slug: ngrok-serviceusers-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The SSHCertificateAuthorities API from ngrok, for sshcertificateauthorities.
  name: ngrok SSH Certificate Authorities API
  slug: ngrok-sshcertificateauthorities-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The SSHCredentials API from ngrok, for sshcredentials.
  name: ngrok SSH Credentials API
  slug: ngrok-sshcredentials-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The SSHHostCertificates API from ngrok, for sshhostcertificates.
  name: ngrok SSH Host Certificates API
  slug: ngrok-sshhostcertificates-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The SSHUserCertificates API from ngrok, for sshusercertificates.
  name: ngrok SSH User Certificates API
  slug: ngrok-sshusercertificates-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The StaticBackends API from ngrok, for staticbackends.
  name: ngrok Static Backends API
  slug: ngrok-staticbackends-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The TCPEdgeBackendModule API from ngrok, for tcpedgebackendmodule.
  name: ngrok TCP Edge Backend Module API
  slug: ngrok-tcpedgebackendmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The TCPEdgeIPRestrictionModule API from ngrok, for tcpedgeiprestrictionmodule.
  name: ngrok TCP Edge IP Restriction Module API
  slug: ngrok-tcpedgeiprestrictionmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The TCPEdgeTrafficPolicyModule API from ngrok, for tcpedgetrafficpolicymodule.
  name: ngrok TCP Edge Traffic Policy Module API
  slug: ngrok-tcpedgetrafficpolicymodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The TLSCertificates API from ngrok, for tlscertificates.
  name: ngrok TLS Certificates API
  slug: ngrok-tlscertificates-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The TLSEdgeBackendModule API from ngrok, for tlsedgebackendmodule.
  name: ngrok TLS Edge Backend Module API
  slug: ngrok-tlsedgebackendmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The TLSEdgeIPRestrictionModule API from ngrok, for tlsedgeiprestrictionmodule.
  name: ngrok TLS Edge IP Restriction Module API
  slug: ngrok-tlsedgeiprestrictionmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The TLSEdgeMutualTLSModule API from ngrok, for tlsedgemutualtlsmodule.
  name: ngrok TLS Edge Mutual TLS Module API
  slug: ngrok-tlsedgemutualtlsmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The TLSEdgeTLSTerminationModule API from ngrok, for tlsedgetlsterminationmodule.
  name: ngrok TLS Edge TLS Termination Module API
  slug: ngrok-tlsedgetlsterminationmodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The TLSEdgeTrafficPolicyModule API from ngrok, for tlsedgetrafficpolicymodule.
  name: ngrok TLS Edge Traffic Policy Module API
  slug: ngrok-tlsedgetrafficpolicymodule-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The TunnelGroupBackends API from ngrok, for tunnelgroupbackends.
  name: ngrok Tunnel Group Backends API
  slug: ngrok-tunnelgroupbackends-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The TunnelSessions API from ngrok, for tunnelsessions.
  name: ngrok Tunnel Sessions API
  slug: ngrok-tunnelsessions-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The Vaults API from ngrok, for vaults.
  name: ngrok Vaults API
  slug: ngrok-vaults-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The WeightedBackends API from ngrok, for weightedbackends.
  name: ngrok Weighted Backends API
  slug: ngrok-weightedbackends-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The Event Sources API from ngrok, for event sources.
  name: ngrok Event Sources API
  slug: ngrok-event-sources-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: The Personal Access Tokens API from ngrok, for personal access tokens.
  name: ngrok Personal Access Tokens API
  slug: ngrok-personal-access-tokens-api
artifact_total: 300
collections:
- collection_type: postman
  name: Ngrok Abuse Reports API
  slug: postman-ngrok-abuse-reports-api
- collection_type: postman
  name: Ngrok Abuse Reports Agent Ingresses API
  slug: postman-ngrok-agent-ingresses-api
- collection_type: postman
  name: Ngrok Abuse Reports API Keys API
  slug: postman-ngrok-api-keys-api
- collection_type: postman
  name: Ngrok Abuse Reports Backends API
  slug: postman-ngrok-backends-api
- collection_type: postman
  name: Ngrok Abuse Reports Certificate Authorities API
  slug: postman-ngrok-certificate-authorities-api
- collection_type: postman
  name: Ngrok Abuse Reports Credentials API
  slug: postman-ngrok-credentials-api
- collection_type: postman
  name: Ngrok Abuse Reports Edges HTTPS API
  slug: postman-ngrok-edges-https-api
- collection_type: postman
  name: Ngrok Abuse Reports Edges TCP API
  slug: postman-ngrok-edges-tcp-api
- collection_type: postman
  name: Ngrok Abuse Reports Edges TLS API
  slug: postman-ngrok-edges-tls-api
- collection_type: postman
  name: Ngrok Abuse Reports Endpoints API
  slug: postman-ngrok-endpoints-api
- collection_type: postman
  name: Ngrok Abuse Reports Event Destinations API
  slug: postman-ngrok-event-destinations-api
- collection_type: postman
  name: Ngrok Abuse Reports Event Subscriptions API
  slug: postman-ngrok-event-subscriptions-api
- collection_type: postman
  name: Ngrok Abuse Reports IP Policies API
  slug: postman-ngrok-ip-policies-api
- collection_type: postman
  name: Ngrok Abuse Reports IP Policy Rules API
  slug: postman-ngrok-ip-policy-rules-api
- collection_type: postman
  name: Ngrok Abuse Reports IP Restrictions API
  slug: postman-ngrok-ip-restrictions-api
- collection_type: postman
  name: Ngrok Abuse Reports Reserved Addresses API
  slug: postman-ngrok-reserved-addresses-api
- collection_type: postman
  name: Ngrok Abuse Reports Reserved Domains API
  slug: postman-ngrok-reserved-domains-api
- collection_type: postman
  name: Ngrok Abuse Reports SSH Certificate Authorities API
  slug: postman-ngrok-ssh-certificate-authorities-api
- collection_type: postman
  name: Ngrok Abuse Reports SSH Credentials API
  slug: postman-ngrok-ssh-credentials-api
- collection_type: postman
  name: Ngrok Abuse Reports SSH Host Certificates API
  slug: postman-ngrok-ssh-host-certificates-api
- collection_type: postman
  name: Ngrok Abuse Reports SSH User Certificates API
  slug: postman-ngrok-ssh-user-certificates-api
- collection_type: postman
  name: Ngrok Abuse Reports TLS Certificates API
  slug: postman-ngrok-tls-certificates-api
- collection_type: postman
  name: Ngrok Abuse Reports Tunnel Sessions API
  slug: postman-ngrok-tunnel-sessions-api
- collection_type: postman
  name: Ngrok Abuse Reports Tunnels API
  slug: postman-ngrok-tunnels-api
- collection_type: open
  name: Ngrok Abuse Reports API
  slug: open-ngrok-abuse-reports-api
- collection_type: open
  name: Ngrok Abuse Reports Agent Ingresses API
  slug: open-ngrok-agent-ingresses-api
- collection_type: open
  name: Ngrok Abuse Reports API Keys API
  slug: open-ngrok-api-keys-api
- collection_type: open
  name: Ngrok API
  slug: open-ngrok-api
- collection_type: open
  name: Ngrok Abuse Reports Backends API
  slug: open-ngrok-backends-api
- collection_type: open
  name: Ngrok Abuse Reports Certificate Authorities API
  slug: open-ngrok-certificate-authorities-api
- collection_type: open
  name: Ngrok Abuse Reports Credentials API
  slug: open-ngrok-credentials-api
- collection_type: open
  name: Ngrok Abuse Reports Edges HTTPS API
  slug: open-ngrok-edges-https-api
- collection_type: open
  name: Ngrok Abuse Reports Edges TCP API
  slug: open-ngrok-edges-tcp-api
- collection_type: open
  name: Ngrok Abuse Reports Edges TLS API
  slug: open-ngrok-edges-tls-api
- collection_type: open
  name: Ngrok Abuse Reports Endpoints API
  slug: open-ngrok-endpoints-api
- collection_type: open
  name: Ngrok Abuse Reports Event Destinations API
  slug: open-ngrok-event-destinations-api
- collection_type: open
  name: Ngrok Abuse Reports Event Subscriptions API
  slug: open-ngrok-event-subscriptions-api
- collection_type: open
  name: Ngrok Abuse Reports IP Policies API
  slug: open-ngrok-ip-policies-api
- collection_type: open
  name: Ngrok Abuse Reports IP Policy Rules API
  slug: open-ngrok-ip-policy-rules-api
- collection_type: open
  name: Ngrok Abuse Reports IP Restrictions API
  slug: open-ngrok-ip-restrictions-api
- collection_type: open
  name: Ngrok Abuse Reports Reserved Addresses API
  slug: open-ngrok-reserved-addresses-api
- collection_type: open
  name: Ngrok Abuse Reports Reserved Domains API
  slug: open-ngrok-reserved-domains-api
- collection_type: open
  name: Ngrok Abuse Reports SSH Certificate Authorities API
  slug: open-ngrok-ssh-certificate-authorities-api
- collection_type: open
  name: Ngrok Abuse Reports SSH Credentials API
  slug: open-ngrok-ssh-credentials-api
- collection_type: open
  name: Ngrok Abuse Reports SSH Host Certificates API
  slug: open-ngrok-ssh-host-certificates-api
- collection_type: open
  name: Ngrok Abuse Reports SSH User Certificates API
  slug: open-ngrok-ssh-user-certificates-api
- collection_type: open
  name: Ngrok Abuse Reports TLS Certificates API
  slug: open-ngrok-tls-certificates-api
- collection_type: open
  name: Ngrok Abuse Reports Tunnel Sessions API
  slug: open-ngrok-tunnel-sessions-api
- collection_type: open
  name: Ngrok Abuse Reports Tunnels API
  slug: open-ngrok-tunnels-api
common:
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ngrok/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ngrok/remark-mdx-github-alerts
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ngrok.com/.well-known/agent-skills/index.json
- group: operate
  title: ''
  type: ChangeLog
  url: https://ngrok.com/changelog
- group: design
  href: https://artifacts.apis.io/ngrok/rules/ngrok-rules.yml
  title: ''
  type: Spectral
  url: rules/ngrok-rules.yml
- group: design
  href: https://artifacts.apis.io/ngrok/rules/ngrok-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ngrok-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ngrok/vocabulary/ngrok-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ngrok-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ngrok/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ngrok/data-model/ngrok-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ngrok-data-model.yml
- group: build
  href: https://artifacts.apis.io/ngrok/cli/ngrok-cli.yml
  title: ''
  type: CLI
  url: cli/ngrok-cli.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.ngrok.com/
- group: design
  href: https://artifacts.apis.io/ngrok/errors/ngrok-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ngrok-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ngrok/conformance/ngrok-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ngrok-conformance.yml
- group: other
  href: https://artifacts.apis.io/ngrok/overlays/ngrok-abuse-reports-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ngrok-abuse-reports-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ngrok/llms/ngrok-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ngrok-llms.txt
- group: agent
  href: https://artifacts.apis.io/ngrok/mcp/ngrok-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ngrok-mcp.yml
- group: auth
  href: https://artifacts.apis.io/ngrok/well-known/ngrok-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ngrok-security.txt
- group: agent
  href: https://artifacts.apis.io/ngrok/well-known/ngrok-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ngrok-well-known.yml
- group: other
  href: https://artifacts.apis.io/ngrok/hosts/ngrok-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ngrok-hosts.yml
- group: build
  href: https://artifacts.apis.io/ngrok/integrations/ngrok-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ngrok-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/ngrok/packages/ngrok-packages.yml
  title: ''
  type: Packages
  url: packages/ngrok-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ngrok.com/tos
- group: auth
  title: ''
  type: Security
  url: https://ngrok.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ngrok.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://ngrok.com/press
- group: start
  title: ''
  type: Login
  url: https://dashboard.ngrok.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ngrok.ai/
- group: commercial
  href: https://artifacts.apis.io/ngrok/plans/ngrok-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ngrok-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ngrok/rate-limits/ngrok-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ngrok-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ngrok/finops/ngrok-finops.yml
  title: ''
  type: FinOps
  url: finops/ngrok-finops.yml
- group: other
  href: https://artifacts.apis.io/ngrok/capabilities/ngrok-capability-edges.yml
  title: ngrok Business Capability Map
  type: CapabilityMap
  url: capabilities/ngrok-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ngrok/ngrok-openapi/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/ngrok/.github/blob/main/CODE_OF_CONDUCT.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/ngrok/ngrok-openapi/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ngrok/overview
- group: agent
  href: https://artifacts.apis.io/ngrok/agentic-access/ngrok-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ngrok-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ngrok/security/ngrok-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ngrok-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ngrok/security/ngrok-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ngrok-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ngrok/security/ngrok-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ngrok-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ngrok/authentication/ngrok-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ngrok-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ngrok
- group: company
  title: ''
  type: Website
  url: https://ngrok.com
- group: docs
  title: ''
  type: Documentation
  url: https://ngrok.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://ngrok.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://ngrok.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://ngrok.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ngrok.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://ngrok.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ngrok.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ngrok
- group: build
  title: Go SDK
  type: SDKs
  url: https://github.com/ngrok/ngrok-go
- group: build
  title: Rust SDK
  type: SDKs
  url: https://github.com/ngrok/ngrok-rust
- group: build
  title: JavaScript SDK
  type: SDKs
  url: https://github.com/ngrok/ngrok-javascript
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/ngrok/ngrok-python
- group: other
  title: Terraform Provider
  type: Terraform
  url: https://registry.terraform.io/providers/ngrok/ngrok/latest
- group: other
  title: Kubernetes Operator
  type: KubernetesOperator
  url: https://github.com/ngrok/ngrok-operator
- group: other
  title: ''
  type: X
  url: https://x.com/ngrokHQ
- group: build
  title: ''
  type: Integrations
  url: https://ngrok.com/docs/integrations
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ngrok/agent-skills
- group: agent
  title: ''
  type: LlmsText
  url: https://ngrok.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/ngrok/data-license/ngrok-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ngrok-data-license.yml
created: '2025-01-08'
description: ngrok is a unified application delivery network for developers, providing secure tunnels, ingress-as-a-service, API gateway, and AI gateway capabilities. It enables developers to expose local services on the public internet, manage edge ingress, and route traffic to AI providers without redeploying applications. ngrok provides a unique URL for each tunnel, traffic policy controls, and a comprehensive REST API for programmatic management of all resources.
finops:
- has_sources: true
  method: derived
  name: ngrok Finops
  primary_unit: account
  service_category: ''
  slug: ngrok-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ngrok.png
json_schemas:
- name: ngrok API Key
  property_count: 7
  slug: api-key
- name: ngrok Endpoint
  property_count: 17
  slug: endpoint
- name: ngrok Event Subscription
  property_count: 7
  slug: event-subscription
- name: ngrok HTTPS Edge
  property_count: 7
  slug: https-edge
- name: ngrok IP Policy
  property_count: 5
  slug: ip-policy
- name: AgentIngressCreate
  property_count: 4
  slug: ngrok-agent-ingress-create
- name: AgentIngressList
  property_count: 3
  slug: ngrok-agent-ingress-list
- name: AgentIngress
  property_count: 10
  slug: ngrok-agent-ingress
- name: AgentIngressUpdate
  property_count: 4
  slug: ngrok-agent-ingress-update
- name: ApplicationSessionList
  property_count: 3
  slug: ngrok-application-session-list
- name: ApplicationSession
  property_count: 11
  slug: ngrok-application-session
- name: ApplicationUserList
  property_count: 3
  slug: ngrok-application-user-list
- name: ApplicationUser
  property_count: 10
  slug: ngrok-application-user
- name: BotUserCreate
  property_count: 2
  slug: ngrok-bot-user-create
- name: BotUserList
  property_count: 3
  slug: ngrok-bot-user-list
- name: BotUser
  property_count: 5
  slug: ngrok-bot-user
- name: BotUserUpdate
  property_count: 3
  slug: ngrok-bot-user-update
- name: CertificateAuthorityCreate
  property_count: 3
  slug: ngrok-certificate-authority-create
- name: CertificateAuthorityList
  property_count: 3
  slug: ngrok-certificate-authority-list
- name: CertificateAuthority
  property_count: 11
  slug: ngrok-certificate-authority
- name: CertificateAuthorityUpdate
  property_count: 3
  slug: ngrok-certificate-authority-update
- name: EdgeBackendReplace
  property_count: 2
  slug: ngrok-edge-backend-replace
- name: EdgeIPRestrictionReplace
  property_count: 2
  slug: ngrok-edge-iprestriction-replace
- name: EdgeMutualTLSReplace
  property_count: 2
  slug: ngrok-edge-mutual-tlsreplace
- name: EdgeRouteBackendReplace
  property_count: 3
  slug: ngrok-edge-route-backend-replace
- name: EdgeRouteCircuitBreakerReplace
  property_count: 3
  slug: ngrok-edge-route-circuit-breaker-replace
- name: EdgeRouteCompressionReplace
  property_count: 3
  slug: ngrok-edge-route-compression-replace
- name: EdgeRouteIPRestrictionReplace
  property_count: 3
  slug: ngrok-edge-route-iprestriction-replace
- name: EdgeRouteOAuthReplace
  property_count: 3
  slug: ngrok-edge-route-oauth-replace
- name: EdgeRouteOIDCReplace
  property_count: 3
  slug: ngrok-edge-route-oidcreplace
- name: EdgeRouteRequestHeadersReplace
  property_count: 3
  slug: ngrok-edge-route-request-headers-replace
- name: EdgeRouteResponseHeadersReplace
  property_count: 3
  slug: ngrok-edge-route-response-headers-replace
- name: EdgeRouteSAMLReplace
  property_count: 3
  slug: ngrok-edge-route-samlreplace
- name: EdgeRouteTrafficPolicyReplace
  property_count: 3
  slug: ngrok-edge-route-traffic-policy-replace
- name: EdgeRouteUserAgentFilterReplace
  property_count: 3
  slug: ngrok-edge-route-user-agent-filter-replace
- name: EdgeRouteWebhookVerificationReplace
  property_count: 3
  slug: ngrok-edge-route-webhook-verification-replace
- name: EdgeRouteWebsocketTCPConverterReplace
  property_count: 3
  slug: ngrok-edge-route-websocket-tcpconverter-replace
- name: EdgeTLSTerminationAtEdgeReplace
  property_count: 2
  slug: ngrok-edge-tlstermination-at-edge-replace
- name: EdgeTLSTerminationReplace
  property_count: 2
  slug: ngrok-edge-tlstermination-replace
- name: EdgeTrafficPolicyReplace
  property_count: 2
  slug: ngrok-edge-traffic-policy-replace
- name: EndpointBackend
  property_count: 2
  slug: ngrok-endpoint-backend
- name: EndpointCircuitBreaker
  property_count: 6
  slug: ngrok-endpoint-circuit-breaker
- name: EndpointCompression
  property_count: 1
  slug: ngrok-endpoint-compression
- name: EndpointIPPolicy
  property_count: 2
  slug: ngrok-endpoint-ippolicy
- name: EndpointMutualTLS
  property_count: 2
  slug: ngrok-endpoint-mutual-tls
- name: EndpointOAuth
  property_count: 7
  slug: ngrok-endpoint-oauth
- name: EndpointOIDC
  property_count: 9
  slug: ngrok-endpoint-oidc
- name: EndpointRequestHeaders
  property_count: 3
  slug: ngrok-endpoint-request-headers
- name: EndpointResponseHeaders
  property_count: 3
  slug: ngrok-endpoint-response-headers
- name: EndpointSAML
  property_count: 15
  slug: ngrok-endpoint-saml
- name: EndpointTLSTermination
  property_count: 3
  slug: ngrok-endpoint-tlstermination
- name: EndpointTrafficPolicy
  property_count: 2
  slug: ngrok-endpoint-traffic-policy
- name: EndpointUserAgentFilter
  property_count: 3
  slug: ngrok-endpoint-user-agent-filter
- name: EndpointWebhookValidation
  property_count: 3
  slug: ngrok-endpoint-webhook-validation
- name: EndpointWebsocketTCPConverter
  property_count: 1
  slug: ngrok-endpoint-websocket-tcpconverter
- name: EventDestinationCreate
  property_count: 4
  slug: ngrok-event-destination-create
- name: EventDestination
  property_count: 7
  slug: ngrok-event-destination
- name: EventDestinationUpdate
  property_count: 5
  slug: ngrok-event-destination-update
- name: EventSourceCreate
  property_count: 2
  slug: ngrok-event-source-create
- name: EventSourceList
  property_count: 2
  slug: ngrok-event-source-list
- name: EventSource
  property_count: 2
  slug: ngrok-event-source
- name: EventSourceUpdate
  property_count: 2
  slug: ngrok-event-source-update
- name: FailoverBackendCreate
  property_count: 3
  slug: ngrok-failover-backend-create
- name: FailoverBackendList
  property_count: 3
  slug: ngrok-failover-backend-list
- name: FailoverBackend
  property_count: 6
  slug: ngrok-failover-backend
- name: FailoverBackendUpdate
  property_count: 4
  slug: ngrok-failover-backend-update
- name: HTTPResponseBackendCreate
  property_count: 5
  slug: ngrok-httpresponse-backend-create
- name: HTTPResponseBackendList
  property_count: 3
  slug: ngrok-httpresponse-backend-list
- name: HTTPResponseBackend
  property_count: 8
  slug: ngrok-httpresponse-backend
- name: HTTPResponseBackendUpdate
  property_count: 6
  slug: ngrok-httpresponse-backend-update
- name: HTTPSEdgeCreate
  property_count: 5
  slug: ngrok-httpsedge-create
- name: HTTPSEdgeList
  property_count: 3
  slug: ngrok-httpsedge-list
- name: HTTPSEdgeRouteCreate
  property_count: 18
  slug: ngrok-httpsedge-route-create
- name: HTTPSEdgeRoute
  property_count: 21
  slug: ngrok-httpsedge-route
- name: HTTPSEdgeRouteUpdate
  property_count: 19
  slug: ngrok-httpsedge-route-update
- name: HTTPSEdge
  property_count: 9
  slug: ngrok-httpsedge
- name: HTTPSEdgeUpdate
  property_count: 6
  slug: ngrok-httpsedge-update
- name: IPPolicyCreate
  property_count: 2
  slug: ngrok-ippolicy-create
- name: IPPolicyList
  property_count: 3
  slug: ngrok-ippolicy-list
- name: IPPolicyRuleCreate
  property_count: 5
  slug: ngrok-ippolicy-rule-create
- name: IPPolicyRuleList
  property_count: 3
  slug: ngrok-ippolicy-rule-list
- name: IPPolicyRule
  property_count: 8
  slug: ngrok-ippolicy-rule
- name: IPPolicyRuleUpdate
  property_count: 4
  slug: ngrok-ippolicy-rule-update
- name: IPPolicy
  property_count: 5
  slug: ngrok-ippolicy
- name: IPPolicyUpdate
  property_count: 3
  slug: ngrok-ippolicy-update
- name: IPRestrictionCreate
  property_count: 5
  slug: ngrok-iprestriction-create
- name: IPRestrictionList
  property_count: 3
  slug: ngrok-iprestriction-list
- name: IPRestriction
  property_count: 8
  slug: ngrok-iprestriction
- name: IPRestrictionUpdate
  property_count: 5
  slug: ngrok-iprestriction-update
- name: Item
  property_count: 1
  slug: ngrok-item
- name: PersonalAccessTokenCreate
  property_count: 3
  slug: ngrok-personal-access-token-create
- name: PersonalAccessTokenList
  property_count: 3
  slug: ngrok-personal-access-token-list
- name: PersonalAccessToken
  property_count: 8
  slug: ngrok-personal-access-token
- name: PersonalAccessTokenUpdate
  property_count: 3
  slug: ngrok-personal-access-token-update
- name: ReservedAddrCreate
  property_count: 3
  slug: ngrok-reserved-addr-create
- name: ReservedAddrList
  property_count: 3
  slug: ngrok-reserved-addr-list
- name: ReservedAddr
  property_count: 7
  slug: ngrok-reserved-addr
- name: ReservedAddrUpdate
  property_count: 3
  slug: ngrok-reserved-addr-update
- name: SecretCreate
  property_count: 6
  slug: ngrok-secret-create
- name: SecretList
  property_count: 3
  slug: ngrok-secret-list
- name: Secret
  property_count: 11
  slug: ngrok-secret
- name: SecretUpdate
  property_count: 5
  slug: ngrok-secret-update
- name: ServiceUserCreate
  property_count: 3
  slug: ngrok-service-user-create
- name: ServiceUserList
  property_count: 3
  slug: ngrok-service-user-list
- name: ServiceUser
  property_count: 6
  slug: ngrok-service-user
- name: ServiceUserUpdate
  property_count: 4
  slug: ngrok-service-user-update
- name: SSHCertificateAuthorityCreate
  property_count: 5
  slug: ngrok-sshcertificate-authority-create
- name: SSHCertificateAuthorityList
  property_count: 3
  slug: ngrok-sshcertificate-authority-list
- name: SSHCertificateAuthority
  property_count: 7
  slug: ngrok-sshcertificate-authority
- name: SSHCertificateAuthorityUpdate
  property_count: 3
  slug: ngrok-sshcertificate-authority-update
- name: SSHCredentialCreate
  property_count: 5
  slug: ngrok-sshcredential-create
- name: SSHCredentialList
  property_count: 3
  slug: ngrok-sshcredential-list
- name: SSHCredential
  property_count: 8
  slug: ngrok-sshcredential
- name: SSHCredentialUpdate
  property_count: 4
  slug: ngrok-sshcredential-update
- name: SSHHostCertificateCreate
  property_count: 7
  slug: ngrok-sshhost-certificate-create
- name: SSHHostCertificateList
  property_count: 3
  slug: ngrok-sshhost-certificate-list
- name: SSHHostCertificate
  property_count: 12
  slug: ngrok-sshhost-certificate
- name: SSHHostCertificateUpdate
  property_count: 3
  slug: ngrok-sshhost-certificate-update
- name: SSHUserCertificateCreate
  property_count: 9
  slug: ngrok-sshuser-certificate-create
- name: SSHUserCertificateList
  property_count: 3
  slug: ngrok-sshuser-certificate-list
- name: SSHUserCertificate
  property_count: 14
  slug: ngrok-sshuser-certificate
- name: SSHUserCertificateUpdate
  property_count: 3
  slug: ngrok-sshuser-certificate-update
- name: StaticBackendCreate
  property_count: 4
  slug: ngrok-static-backend-create
- name: StaticBackendList
  property_count: 3
  slug: ngrok-static-backend-list
- name: StaticBackend
  property_count: 7
  slug: ngrok-static-backend
- name: StaticBackendUpdate
  property_count: 5
  slug: ngrok-static-backend-update
- name: TCPEdgeCreate
  property_count: 6
  slug: ngrok-tcpedge-create
- name: TCPEdgeList
  property_count: 3
  slug: ngrok-tcpedge-list
- name: TCPEdge
  property_count: 9
  slug: ngrok-tcpedge
- name: TCPEdgeUpdate
  property_count: 7
  slug: ngrok-tcpedge-update
- name: TLSCertificateCreate
  property_count: 4
  slug: ngrok-tlscertificate-create
- name: TLSCertificateList
  property_count: 3
  slug: ngrok-tlscertificate-list
- name: TLSCertificate
  property_count: 21
  slug: ngrok-tlscertificate
- name: TLSCertificateUpdate
  property_count: 3
  slug: ngrok-tlscertificate-update
- name: TLSEdgeCreate
  property_count: 8
  slug: ngrok-tlsedge-create
- name: TLSEdgeList
  property_count: 3
  slug: ngrok-tlsedge-list
- name: TLSEdge
  property_count: 11
  slug: ngrok-tlsedge
- name: TLSEdgeUpdate
  property_count: 9
  slug: ngrok-tlsedge-update
- name: TunnelGroupBackendCreate
  property_count: 3
  slug: ngrok-tunnel-group-backend-create
- name: TunnelGroupBackendList
  property_count: 3
  slug: ngrok-tunnel-group-backend-list
- name: TunnelGroupBackend
  property_count: 7
  slug: ngrok-tunnel-group-backend
- name: TunnelGroupBackendUpdate
  property_count: 4
  slug: ngrok-tunnel-group-backend-update
- name: TunnelSessionList
  property_count: 3
  slug: ngrok-tunnel-session-list
- name: TunnelSession
  property_count: 10
  slug: ngrok-tunnel-session
- name: TunnelSessionsUpdate
  property_count: 1
  slug: ngrok-tunnel-sessions-update
- name: VaultCreate
  property_count: 3
  slug: ngrok-vault-create
- name: VaultList
  property_count: 3
  slug: ngrok-vault-list
- name: Vault
  property_count: 9
  slug: ngrok-vault
- name: VaultUpdate
  property_count: 4
  slug: ngrok-vault-update
- name: WeightedBackendCreate
  property_count: 3
  slug: ngrok-weighted-backend-create
- name: WeightedBackendList
  property_count: 3
  slug: ngrok-weighted-backend-list
- name: WeightedBackend
  property_count: 6
  slug: ngrok-weighted-backend
- name: WeightedBackendUpdate
  property_count: 4
  slug: ngrok-weighted-backend-update
- name: ngrok Reserved Address
  property_count: 7
  slug: reserved-addr
- name: ngrok Reserved Domain
  property_count: 12
  slug: reserved-domain
- name: ngrok TCP Edge
  property_count: 8
  slug: tcp-edge
- name: ngrok TLS Certificate
  property_count: 13
  slug: tls-certificate
- name: ngrok TLS Edge
  property_count: 10
  slug: tls-edge
- name: ngrok Tunnel Session
  property_count: 10
  slug: tunnel-session
- name: ngrok Tunnel
  property_count: 12
  slug: tunnel
jsonld:
- class_count: 0
  name: Ngrok Context
  property_count: 12
  slug: ngrok-context
layout: provider
mcp_servers:
- description: Remote MCP server at ngrok.com over HTTP; 3 tools listed.
  name: ngrok MCP Server
  slug: ngrok
modified: '2026-05-30'
name: ngrok
nav: Providers
network: true
overview: 'ngrok publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 77 APIs, including Abuse Reports API, Agent Ingresses API, API Keys API, and 74 more. Tagged areas include AI Gateway, API Gateway, Compute, Developer Tools, and Gateways.


  The ngrok catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  ngrok''s developer surface includes changelog, CLI, authentication, documentation, API reference, getting-started guide, engineering blog, and 54 more developer resources.'
plans:
- name: ngrok Plans Pricing
  plan_count: 2
  slug: ngrok-plans-pricing
- name: ngrok Price Estimates
  plan_count: 0
  slug: ngrok-price-estimates
random_paper: 25
rate_limits:
- limit_count: 5
  name: ngrok Rate Limits
  slug: ngrok-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: ngrok — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ngrok-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: ngrok API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 8
  slug: ngrok-rules
score:
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: base
      contribution: -2.7
      facet: open_source
      score: 40.6
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.26
  coverage:
    artifact_dirs: 42
    catalog_earned: 76.8
    catalog_earned_first_party: 8.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 84.3
    discoverability: 91.7
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 40.6
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 98.7
      total: 77
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ngrok/ngrok-2026-06-20T190307.png
security:
- kind: authentication
  name: ngrok Authentication
  slug: ngrok-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: ngrok Domain Security
  slug: ngrok-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ngrok Vulnerability Disclosure
  slug: ngrok-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: ngrok Trust Center
  slug: ngrok-trust-center
  summary_line: SOC 2, HIPAA, GDPR
skill_count: 1
skills:
- name: expose-localhost
  slug: expose-localhost
slug: ngrok
tags:
- AI Gateway
- API Gateway
- Compute
- Developer Tools
- Gateways
- Ingress
- Platform
- Proxies
- Servers
- Tunnels
website: https://ngrok.com
---
