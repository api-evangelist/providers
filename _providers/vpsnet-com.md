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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 168
  human_in_the_loop: 8
  name: VPSnet Agentic Access
  operation_count: 324
  slug: vpsnet-com-agentic-access
  summary_line: 324 operations · 168 acting · 8 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: Customer account and API-key metadata.
  name: VPSnet Account API
  slug: vpsnet-com-account-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: Per-service VPSnet AI assistant helpers - session bootstrap, SSH key deployment, and usage/billing status. Bootstrap and SSH key deployment require an interactive portal session and reject X-API-KEY c
  name: VPSnet AI Assistant API
  slug: vpsnet-com-ai-assistant-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: Remote AI applications (MCP clients) connected to a VPSnet account through OAuth 2.1 (authorization code + S256 PKCE; public clients, clients with a secret, and applications the customer creates in th
  name: VPSnet AI connections API
  slug: vpsnet-com-ai-connections-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: Paid DV/OV/EV certificate catalog, quotation, ordering, DCV status, portable public-certificate download, managed ACME subscriptions, and no-cost DV issuance through operational Let's Encrypt, ZeroSSL
  name: VPSnet Certificates API
  slug: vpsnet-com-certificates-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: 'Managed dedicated (bare-metal) servers: management view, power and day-2 actions (console, rescue, ISO attach and eject, restart, boot from CD), custom ISO uploads and stored power history. Reads requ'
  name: VPSnet Dedicated servers API
  slug: vpsnet-com-dedicated-servers-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: Authoritative DNS hosting (PowerDNS). Zone/record reads need dns:read, writes need dns:write, DNSSEC changes need dnssec:manage. PTR/reverse DNS is managed via the service rDNS flow, not DNS zones.
  name: VPSnet DNS API
  slug: vpsnet-com-dns-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: Domain registration, transfer, renewal, and management. Read tools need the domains:read API-key scope; contact/nameserver writes need domains:manage; paid actions (register/transfer/renew/restore) ne
  name: VPSnet Domains API
  slug: vpsnet-com-domains-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: Firecracker Functions - serverless-style code execution in isolated microVMs. Invocations are usage-billed (CPU + memory seconds).
  name: VPSnet Functions API
  slug: vpsnet-com-functions-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: Macro payments
  name: VPSnet Macro payments API
  slug: vpsnet-com-macro-payments-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: SMS keyword payment integrations and callback delivery.
  name: VPSnet Micro payments API
  slug: vpsnet-com-micro-payments-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: Coming-soon prepaid Firecracker SSH servers with a fixed hard TTL. Customer quote and create operations are currently disabled and return tempVmComingSoon without starting a payment. Read operations r
  name: VPSnet On-demand servers API
  slug: vpsnet-com-on-demand-servers-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: Public product configuration and authenticated order preview/confirmation.
  name: VPSnet Ordering API
  slug: vpsnet-com-ordering-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: Account-owned network and port intent, reservation eligibility, and operation polling.
  name: VPSnet Private networking API
  slug: vpsnet-com-private-networking-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: Public endpoints (no auth)
  name: VPSnet Public API
  slug: vpsnet-com-public-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: Unified paid restore from automatic off-node backups (Cloud VPS and Firecracker VPS). Requesting a restore charges the restore price (+VAT) from the account balance. Full-service restores overwrite th
  name: VPSnet Restore API
  slug: vpsnet-com-restore-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: The SecurityGroups API from VPSnet, for securitygroups.
  name: VPSnet Security Groups API
  slug: vpsnet-com-securitygroups-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: The server's 2FA lock ("2FA užraktas"). While it is switched on, every operation that changes the server, or hands out what is inside it, answers 423 serviceTwoFactorLocked unless this browser session
  name: VPSnet Service 2FA lock API
  slug: vpsnet-com-service-2fa-lock-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: 'The panel file manager of a Cloud VPS or Firecracker server: list, view, search, download, upload, write (compare-and-swap), mkdir, move and delete, with the path policy of the server (/proc, /sys, /d'
  name: VPSnet Service files API
  slug: vpsnet-com-service-files-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: Customer services.
  name: VPSnet Services API
  slug: vpsnet-com-services-api
- baseURL: https://api.vpsnet.com
  baseurl_source: declared
  description: Disk snapshots. Cloud VPS (KVM) services use /snapshots; Firecracker VPS services use /firecracker/snapshots (temporary snapshots with a free window, then billed per GB while kept). Rollback is destru
  name: VPSnet Snapshots API
  slug: vpsnet-com-snapshots-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/vpsnet-com/capabilities/vpsnet-com-capability-edges.yml
  title: VPSnet Business Capability Map
  type: CapabilityMap
  url: capabilities/vpsnet-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vpsnet-com/agentic-access/vpsnet-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vpsnet-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vpsnet-com/rules/vpsnet-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vpsnet-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vpsnet-com/json-ld/vpsnet-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vpsnet-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/vpsnet-com/vocabulary/vpsnet-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vpsnet-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vpsnet-com/data-model/vpsnet-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vpsnet-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/vpsnet-com/conventions/vpsnet-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vpsnet-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/vpsnet-com/conventions/vpsnet-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vpsnet-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vpsnet-com/security/vpsnet-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vpsnet-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/vpsnet-com/errors/vpsnet-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vpsnet-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vpsnet-com/conformance/vpsnet-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vpsnet-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vpsnet-com/llms/vpsnet-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vpsnet-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/vpsnet-com/well-known/vpsnet-com-vpsnet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vpsnet-com-vpsnet-security.txt
- group: auth
  href: https://artifacts.apis.io/vpsnet-com/well-known/vpsnet-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vpsnet-com-security.txt
- group: agent
  href: https://artifacts.apis.io/vpsnet-com/well-known/vpsnet-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vpsnet-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vpsnet-com/hosts/vpsnet-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vpsnet-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/vpsnet-com/packages/vpsnet-com-packages.yml
  title: ''
  type: SDKs
  url: packages/vpsnet-com-packages.yml
- group: build
  href: https://artifacts.apis.io/vpsnet-com/packages/vpsnet-com-packages.yml
  title: ''
  type: Packages
  url: packages/vpsnet-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.vpsnet.com/en/help/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vpsnet.com/en/information/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.vpsnet.com/en/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.vpsnet.com/en/applications/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.vpsnet.com/en/information/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.vpsnet.com/en/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.vpsnet.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/vpsnet-com/scopes/vpsnet-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vpsnet-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/vpsnet-com/authentication/vpsnet-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vpsnet-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vpsnet-com/security/vpsnet-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vpsnet-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vpsnet-com/security/vpsnet-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vpsnet-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vpsnet.com/en/
created: '2026-11-28'
description: VPSnet, operated by UAB Esnet, is a Lithuanian provider of cloud VPS, dedicated servers, and data‑center services. Since 2007 the company has built a Tier III‑class data centre, offering AI‑managed virtual servers, container VPS, and on‑demand infrastructure with high availability (SLA up to 99.95%). It serves over 64 000 clients with more than 11 000 servers, emphasizing security, daily backups, and green‑energy powered operations.
image: https://www.vpsnet.com/static/img/og-image.png
json_schemas:
- name: AccountEventResponse
  property_count: 5
  slug: vpsnet-com-account-event-response
- name: BareMetalServiceView
  property_count: 23
  slug: vpsnet-com-bare-metal-service-view
- name: DnsZoneVerification
  property_count: 17
  slug: vpsnet-com-dns-zone-verification
- name: OrderConfigurationRequest
  property_count: 17
  slug: vpsnet-com-order-configuration-request
- name: PublicTld
  property_count: 31
  slug: vpsnet-com-public-tld
- name: service
  property_count: 13
  slug: vpsnet-com-service
jsonld:
- class_count: 120
  name: Vpsnet Com Context
  property_count: 352
  slug: vpsnet-com-context
layout: provider
modified: '2026-11-28'
name: VPSnet
nav: Providers
network: true
overview: 'VPSnet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Account API, AI Assistant API, AI connections API, and 17 more. Tagged areas include Cloud, Hosting, VPS, Dedicated Servers, and Lithuania.


  The VPSnet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  VPSnet''s developer surface includes support, documentation, changelog, engineering blog, API reference, authentication, and 24 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: VPSnet API Rules
  rule_count: 71
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 13
  slug: vpsnet-com-rules
scopes:
- name: VPSnet Scopes
  scope_count: 19
  slug: vpsnet-com-scopes
  summary_line: 19 scopes · authorizationCode
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 43.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.17
  coverage:
    artifact_dirs: 23
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 68.7
    developer_ergonomics: 41.9
    discoverability: 83.9
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - lithuania
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
security:
- kind: authentication
  name: VPSnet Authentication
  slug: vpsnet-com-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: VPSnet Domain Security
  slug: vpsnet-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VPSnet Vulnerability Disclosure
  slug: vpsnet-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vpsnet-com
tags:
- Cloud
- Hosting
- VPS
- Dedicated Servers
- Lithuania
website: https://www.vpsnet.com/en/
---
