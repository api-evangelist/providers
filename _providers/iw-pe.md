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
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: WIPE Agentic Access
  operation_count: 1
  slug: iw-pe-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://around.iw.pe
  baseurl_source: declared
  description: The Around API from WIPE — 1 operation(s) for around.
  name: WIPE Around API
  slug: iw-pe-around-api
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/iw-pe/capabilities/iw-pe-capability-edges.yml
  title: WIPE Business Capability Map
  type: CapabilityMap
  url: capabilities/iw-pe-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/iw-pe/agentic-access/iw-pe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/iw-pe-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/iw-pe/rules/iw-pe-rules.yml
  title: ''
  type: Spectral
  url: rules/iw-pe-rules.yml
- group: design
  href: https://artifacts.apis.io/iw-pe/errors/iw-pe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/iw-pe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/iw-pe/conformance/iw-pe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iw-pe-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iw-pe/llms/iw-pe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iw-pe-llms.txt
- group: agent
  href: https://artifacts.apis.io/iw-pe/well-known/iw-pe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iw-pe-well-known.yml
- group: other
  href: https://artifacts.apis.io/iw-pe/hosts/iw-pe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iw-pe-hosts.yml
- group: other
  href: https://artifacts.apis.io/iw-pe/vendors/iw-pe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iw-pe-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://beauty.iw.pe/guides
- group: auth
  href: https://artifacts.apis.io/iw-pe/security/iw-pe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iw-pe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iw.pe/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iw.pe/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iw.pe/terms
- group: operate
  title: ''
  type: Support
  url: https://iw.pe/support
created: '2026-11-12'
description: WIPE provides AI‑generated business websites built from existing social media or online profiles. Users can create a site by linking Instagram, Facebook, LinkedIn, or Google Business pages, and the service assembles a customized website with tools for beauty, care, art, and local businesses. The platform offers free trials, supports multiple languages, and publishes apps on Apple App Store and Google Play. WIPE emphasizes privacy, using only publicly available professional information and not signing into third‑party platforms.
image: https://iw.pe/brand/wipe-social.png
layout: provider
modified: '2026-11-12'
name: WIPE
nav: Providers
network: true
overview: 'WIPE publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Around API. Tagged areas include Artificial Intelligence, Website Builder, Business Tools, Multi-language, and Privacy-Focused.


  The WIPE catalog on APIs.io includes 1 Spectral governance ruleset.


  WIPE''s developer surface includes documentation, support, and 13 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: WIPE API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: iw-pe-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 33.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.54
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
    developer_ergonomics: 14.0
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/iw-pe/iw-pe-2026-12-08T221453.png
security:
- kind: domain-security
  name: WIPE Domain Security
  slug: iw-pe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iw-pe
tags:
- Artificial Intelligence
- Website Builder
- Business Tools
- Multi-language
- Privacy-Focused
website: https://iw.pe/
---
