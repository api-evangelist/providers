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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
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
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.7
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 18
  human_in_the_loop: 1
  name: Quackr Agentic Access
  operation_count: 36
  slug: quackr-io-agentic-access
  summary_line: 36 operations · 18 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: Operations for managing account details and balance
  name: Quackr Account API
  slug: quackr-io-account-api
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: Operations for checking phone number availability and inventory
  name: Quackr Inventory API
  slug: quackr-io-inventory-api
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: Operations for purchasing and managing per-service dedicated phone numbers. Each number is exclusively assigned to receive SMS from a single service (e.g. WhatsApp, Telegram, Google) for long-term use
  name: Quackr Per-Service Numbers API
  slug: quackr-io-per-service-numbers-api
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: Operations for purchasing, managing, and receiving SMS on unlimited phone numbers. Includes pricing, inventory, nicknames, and number management.
  name: Quackr Phone Numbers (Unlimited) API
  slug: quackr-io-phone-numbers-unlimited-api
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: 'Residential proxy data, bought by the GB from your account balance. Your account has one proxy login: buy data with POST /proxies/purchase, then read the host, ports, username and password from GET /p'
  name: Quackr Residential Proxies API
  slug: quackr-io-residential-proxies-api
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: Operations for creating and managing virtual credit cards. Cards are funded from your account balance and can be used for online purchases.
  name: Quackr Virtual Cards API
  slug: quackr-io-virtual-cards-api
- baseURL: https://api.quackr.io
  baseurl_source: declared
  description: Operations for managing webhook URLs for SMS notifications
  name: Quackr Webhooks API
  slug: quackr-io-webhooks-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/quackr-io/capabilities/quackr-io-capability-edges.yml
  title: Quackr Business Capability Map
  type: CapabilityMap
  url: capabilities/quackr-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quackr-io/agentic-access/quackr-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quackr-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/quackr-io/rules/quackr-io-rules.yml
  title: ''
  type: Spectral
  url: rules/quackr-io-rules.yml
- group: design
  href: https://artifacts.apis.io/quackr-io/vocabulary/quackr-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/quackr-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/quackr-io/errors/quackr-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/quackr-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/quackr-io/conformance/quackr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quackr-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/quackr-io/llms/quackr-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quackr-io-llms.txt
- group: other
  href: https://artifacts.apis.io/quackr-io/hosts/quackr-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quackr-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/quackr-io/vendors/quackr-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quackr-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/quackr-io/authentication/quackr-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quackr-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/quackr-io/security/quackr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quackr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://quackr.io/
created: '2026-11-22'
description: Quackr provides temporary and virtual phone numbers for SMS verification, offering free and paid options across many countries. It also supplies residential proxies, private email, VPN, and AI agent phone numbers. The platform includes developer tools via an API and MCP server, targeting individuals, teams, and enterprises seeking privacy and secure communications.
layout: provider
modified: '2026-11-22'
name: Quackr
nav: Providers
network: true
overview: 'Quackr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Inventory API, Per-Service Numbers API, and 4 more. Tagged areas include Communications, Privacy, Virtual Numbers, and Telephony.


  The Quackr catalog on APIs.io includes 1 Spectral governance ruleset.


  Quackr''s developer surface includes authentication and 11 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Quackr API Rules
  rule_count: 48
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 4
  slug: quackr-io-rules
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.33
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 54.3
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Quackr Authentication
  slug: quackr-io-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Quackr Domain Security
  slug: quackr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quackr-io
tags:
- Communications
- Privacy
- Virtual Numbers
- Telephony
website: https://quackr.io/
---
