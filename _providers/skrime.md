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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SKRIME Agentic Access
  operation_count: 86
  slug: skrime-agentic-access
  summary_line: 86 operations
api_count: 1
apis:
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: Account
  name: SKRIME Account API
  slug: skrime-account-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: ASN
  name: SKRIME Asn API
  slug: skrime-asn-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: Dedicated Server
  name: SKRIME Dedicated API
  slug: skrime-dedicated-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: DNS Zone
  name: SKRIME Dns API
  slug: skrime-dns-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: Domain
  name: SKRIME Domain API
  slug: skrime-domain-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: TeamSpeak Instanz
  name: SKRIME Instance API
  slug: skrime-instance-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: IPv4 Netz
  name: SKRIME Ipv4 API
  slug: skrime-ipv4-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: IPv6 Netz
  name: SKRIME Ipv6 API
  slug: skrime-ipv6-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: Tools
  name: SKRIME Other API
  slug: skrime-other-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: Produkt
  name: SKRIME Product API
  slug: skrime-product-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: Proxmox Backup
  name: SKRIME Proxmox Backup API
  slug: skrime-proxmox-backup-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: KVM Server
  name: SKRIME Server API
  slug: skrime-server-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: SSL Zertifikat
  name: SKRIME Ssl API
  slug: skrime-ssl-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: Statusseite
  name: SKRIME Status API
  slug: skrime-status-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: Statusseite (öffentlich)
  name: SKRIME Statuspage API
  slug: skrime-statuspage-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: Ticket
  name: SKRIME Support API
  slug: skrime-support-api
- baseURL: https://skrime.eu/sandbox
  baseurl_source: declared
  description: Webspace
  name: SKRIME Webspace API
  slug: skrime-webspace-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/skrime/capabilities/skrime-capability-edges.yml
  title: SKRIME Business Capability Map
  type: CapabilityMap
  url: capabilities/skrime-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/skrime/agentic-access/skrime-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skrime-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/skrime/rules/skrime-rules.yml
  title: ''
  type: Spectral
  url: rules/skrime-rules.yml
- group: design
  href: https://artifacts.apis.io/skrime/json-ld/skrime-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skrime-context.jsonld
- group: design
  href: https://artifacts.apis.io/skrime/vocabulary/skrime-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skrime-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/skrime/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/skrime/data-model/skrime-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skrime-data-model.yml
- group: auth
  href: https://artifacts.apis.io/skrime/security/skrime-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/skrime-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/skrime/errors/skrime-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skrime-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skrime/conformance/skrime-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skrime-conformance.yml
- group: agent
  href: https://artifacts.apis.io/skrime/llms/skrime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skrime-llms.txt
- group: auth
  href: https://artifacts.apis.io/skrime/well-known/skrime-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skrime-security.txt
- group: auth
  href: https://artifacts.apis.io/skrime/well-known/skrime-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skrime-api-security.txt
- group: agent
  href: https://artifacts.apis.io/skrime/well-known/skrime-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skrime-well-known.yml
- group: other
  href: https://artifacts.apis.io/skrime/hosts/skrime-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skrime-hosts.yml
- group: other
  href: https://artifacts.apis.io/skrime/vendors/skrime-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skrime-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skrime/authentication/skrime-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skrime-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skrime/security/skrime-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skrime-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skrime/security/skrime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skrime-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skrime.eu
- group: docs
  title: ''
  type: Documentation
  url: https://skrime.eu/docs
- group: operate
  title: ''
  type: Support
  url: https://skrime.eu/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skrime.eu/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skrime.eu/tos
- group: start
  title: ''
  type: SignUp
  url: https://skrime.eu/register
- group: start
  title: ''
  type: Login
  url: https://skrime.eu/login
created: '2026-11-11'
description: SKRIME provides European-hosted cloud infrastructure services, offering sandbox and live APIs for managing accounts, products, KVM servers, dedicated servers, TeamSpeak instances, webspaces, domains, DNS zones, SSL certificates, Proxmox backups, and IPv4 allocations. The read‑only OpenAPI specification details 86 operations in German with English structure, accessible at https://skrime.eu/docs/openapi-read.json. SKRIME targets developers needing programmatic control over hosting resources, emphasizing data protection under EU regulations.
json_schemas:
- name: Envelope
  property_count: 3
  slug: skrime-envelope
jsonld:
- class_count: 1
  name: Skrime Context
  property_count: 3
  slug: skrime-context
layout: provider
modified: '2026-11-11'
name: SKRIME
nav: Providers
network: true
overview: 'SKRIME publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Asn API, Dedicated API, and 14 more. Tagged areas include Company, Cloud, Hosting, Infrastructure, and EU.


  The SKRIME catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SKRIME''s developer surface includes authentication, documentation, support, signup flow, and 22 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: SKRIME API Rules
  rule_count: 60
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 6
  slug: skrime-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 39.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.61
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 31.9
    discoverability: 69.6
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: SKRIME Authentication
  slug: skrime-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SKRIME Domain Security
  slug: skrime-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SKRIME Vulnerability Disclosure
  slug: skrime-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: skrime
tags:
- Company
- Cloud
- Hosting
- Infrastructure
- EU
website: https://skrime.eu
---
