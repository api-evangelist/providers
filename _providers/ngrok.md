---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: full
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 79
  human_in_the_loop: 1
  name: ngrok Agentic Access
  operation_count: 134
  slug: ngrok-agentic-access
  summary_line: 134 operations · 79 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Abuse Reports allow you to submit reports of abusive endpoints.
  name: ngrok Abuse Reports API
  slug: ngrok-abuse-reports-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Agent Ingresses are the addresses ngrok agents connect to.
  name: ngrok Agent Ingresses API
  slug: ngrok-agent-ingresses-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: API Keys are used to authenticate to the ngrok API.
  name: ngrok API Keys API
  slug: ngrok-api-keys-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Backends define how traffic is handled, including tunnel group, weighted, failover, HTTP response, and static address backends.
  name: ngrok Backends API
  slug: ngrok-backends-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Certificate Authorities are x509 certificates used for mutual TLS authentication.
  name: ngrok Certificate Authorities API
  slug: ngrok-certificate-authorities-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Tunnel Credentials are authtokens used to start ngrok tunnels.
  name: ngrok Credentials API
  slug: ngrok-credentials-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: HTTPS Edges define HTTPS endpoints with routes and modules.
  name: ngrok Edges HTTPS API
  slug: ngrok-edges-https-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: TCP Edges define TCP endpoints for non-HTTP protocols.
  name: ngrok Edges TCP API
  slug: ngrok-edges-tcp-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: TLS Edges define TLS endpoints with TLS termination and mutual TLS.
  name: ngrok Edges TLS API
  slug: ngrok-edges-tls-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Endpoints represent the public URLs of active tunnels and edges.
  name: ngrok Endpoints API
  slug: ngrok-endpoints-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Event Destinations define where event data is sent.
  name: ngrok Event Destinations API
  slug: ngrok-event-destinations-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Event Subscriptions define which events trigger notifications.
  name: ngrok Event Subscriptions API
  slug: ngrok-event-subscriptions-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: IP Policies contain rules to allow or deny traffic from IP ranges.
  name: ngrok IP Policies API
  slug: ngrok-ip-policies-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: IP Policy Rules are CIDR-based allow/deny rules within an IP Policy.
  name: ngrok IP Policy Rules API
  slug: ngrok-ip-policy-rules-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: IP Restrictions apply IP Policies to specific ngrok resources.
  name: ngrok IP Restrictions API
  slug: ngrok-ip-restrictions-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Reserved Addresses are static TCP addresses for TCP tunnels.
  name: ngrok Reserved Addresses API
  slug: ngrok-reserved-addresses-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Reserved Domains are custom hostnames for HTTP/HTTPS/TLS tunnels.
  name: ngrok Reserved Domains API
  slug: ngrok-reserved-domains-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: SSH Certificate Authorities manage keys for signing SSH certificates.
  name: ngrok SSH Certificate Authorities API
  slug: ngrok-ssh-certificate-authorities-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: SSH Credentials are public keys for authenticating SSH tunnel sessions.
  name: ngrok SSH Credentials API
  slug: ngrok-ssh-credentials-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: SSH Host Certificates authenticate ngrok tunnel servers to clients.
  name: ngrok SSH Host Certificates API
  slug: ngrok-ssh-host-certificates-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: SSH User Certificates authenticate users to ngrok SSH tunnel servers.
  name: ngrok SSH User Certificates API
  slug: ngrok-ssh-user-certificates-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: TLS Certificates are x509 certificate/key pairs used to terminate TLS traffic.
  name: ngrok TLS Certificates API
  slug: ngrok-tls-certificates-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Tunnel Sessions represent running ngrok agent connections.
  name: ngrok Tunnel Sessions API
  slug: ngrok-tunnel-sessions-api
- baseURL: https://api.ngrok.com
  baseurl_source: declared
  description: Tunnels represent individual tunnels within a tunnel session.
  name: ngrok Tunnels API
  slug: ngrok-tunnels-api
artifact_total: 98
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
  title: ''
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
  title: ''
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
- group: operate
  title: ''
  type: ChangeLog
  url: https://ngrok.com/docs/changelog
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
- group: agent
  title: ''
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
overview: 'ngrok publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Abuse Reports API, Agent Ingresses API, API Keys API, and 21 more. Tagged areas include AI Gateway, API Gateway, Compute, Developer Tools, and Gateways.


  The ngrok catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ngrok''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, changelog, pricing, and 27 more developer resources.'
plans:
- name: ngrok Plans Pricing
  plan_count: 4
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
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 15.1
      score: 27.5
      weight: 0.15
    - against: base
      contribution: -4.04
      facet: open_source
      score: 15.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.52
  coverage:
    artifact_dirs: 27
    catalog_earned: 75.3
    catalog_earned_first_party: 12.0
    catalog_gap: 39.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 9.8
    contract_quality: 71.7
    developer_ergonomics: 71.9
    discoverability: 75.0
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 15.0
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 24
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
