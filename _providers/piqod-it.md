---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: paginated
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
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PIQOD Agentic Access
  operation_count: 3
  slug: piqod-it-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://piqod.it
  baseurl_source: declared
  description: The Oracle API from PIQOD — 3 operation(s) for oracle.
  name: PIQOD Oracle API
  slug: piqod-it-oracle-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/piqod-it/capabilities/piqod-it-capability-edges.yml
  title: PIQOD Business Capability Map
  type: CapabilityMap
  url: capabilities/piqod-it-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/piqod-it/agentic-access/piqod-it-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/piqod-it-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/piqod-it/rules/piqod-it-rules.yml
  title: ''
  type: Spectral
  url: rules/piqod-it-rules.yml
- group: auth
  title: ''
  type: Security
  url: https://piqod.it/it/privacy
- group: design
  href: https://artifacts.apis.io/piqod-it/errors/piqod-it-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/piqod-it-problem-types.yml
- group: design
  href: https://artifacts.apis.io/piqod-it/conformance/piqod-it-conformance.yml
  title: ''
  type: Conformance
  url: conformance/piqod-it-conformance.yml
- group: agent
  href: https://artifacts.apis.io/piqod-it/llms/piqod-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/piqod-it-llms.txt
- group: auth
  href: https://artifacts.apis.io/piqod-it/well-known/piqod-it-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/piqod-it-security.txt
- group: agent
  href: https://artifacts.apis.io/piqod-it/well-known/piqod-it-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/piqod-it-well-known.yml
- group: other
  href: https://artifacts.apis.io/piqod-it/hosts/piqod-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/piqod-it-hosts.yml
- group: other
  href: https://artifacts.apis.io/piqod-it/vendors/piqod-it-vendors.yml
  title: ''
  type: Vendors
  url: vendors/piqod-it-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://piqod.it/it/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://piqod.it/it/privacy
- group: company
  title: ''
  type: Blog
  url: https://piqod.it/it/blog
- group: auth
  href: https://artifacts.apis.io/piqod-it/security/piqod-it-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/piqod-it-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/piqod-it/security/piqod-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/piqod-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://piqod.it/
created: '2026-11-21'
description: PIQOD is an online platform that aggregates and sells tickets for attractions, tours, and skip‑the‑line experiences worldwide. It partners with providers like Viator, Tiqets, and Headout to offer travelers curated activities, price comparisons, and easy booking across destinations. The site presents official listings, user reviews, and multilingual support, positioning itself as a one‑stop marketplace for travel experiences.
image: https://piqod.it/piqod-logo.png
layout: provider
modified: '2026-11-21'
name: PIQOD
nav: Providers
network: true
overview: 'PIQOD publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Oracle API. Tagged areas include Travel, Tours, Ticketing, Attractions, and Booking.


  The PIQOD catalog on APIs.io includes 1 Spectral governance ruleset.


  PIQOD''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: PIQOD API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: piqod-it-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 32.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 2.3
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: PIQOD Domain Security
  slug: piqod-it-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PIQOD Vulnerability Disclosure
  slug: piqod-it-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: piqod-it
tags:
- Travel
- Tours
- Ticketing
- Attractions
- Booking
website: https://piqod.it/
---
