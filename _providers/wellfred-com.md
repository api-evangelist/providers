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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Wellfred Agentic Access
  operation_count: 1
  slug: wellfred-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Public WellFred discovery, guest RFQs and booking intents.
  name: WellFred API
  slug: wellfred-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/wellfred-com/agentic-access/wellfred-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wellfred-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wellfred-com/rules/wellfred-com-rules.yml
  title: ''
  type: Spectral
  url: rules/wellfred-com-rules.yml
- group: design
  href: https://artifacts.apis.io/wellfred-com/vocabulary/wellfred-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wellfred-com-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/wellfred-com/security/wellfred-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/wellfred-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/wellfred-com/conformance/wellfred-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wellfred-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wellfred-com/llms/wellfred-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wellfred-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wellfred-com/a2a/wellfred-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wellfred-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/wellfred-com/well-known/wellfred-com-wellfred-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wellfred-com-wellfred-security.txt
- group: auth
  href: https://artifacts.apis.io/wellfred-com/well-known/wellfred-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wellfred-com-security.txt
- group: agent
  href: https://artifacts.apis.io/wellfred-com/well-known/wellfred-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wellfred-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/wellfred-com/hosts/wellfred-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wellfred-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/wellfred-com/vendors/wellfred-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wellfred-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.wellfred.com/login
- group: auth
  href: https://artifacts.apis.io/wellfred-com/security/wellfred-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wellfred-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wellfred-com/security/wellfred-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellfred-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://app.wellfred.com/
- group: docs
  title: ''
  type: Documentation
  url: https://app.wellfred.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://app.wellfred.com/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://app.wellfred.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.wellfred.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.wellfred.com/privacy-policy
created: '2026-11-28'
description: Wellfred is a platform that connects users with trusted local service providers, classes, and events in Costa Rica. It helps discover and book experiences ranging from wellness services to educational workshops, ensuring quality and reliability through vetted providers. The service aims to simplify finding local experiences while supporting community businesses.
image: https://app.wellfred.com/images/og/wellfred-default.png
layout: provider
modified: '2026-11-28'
name: Wellfred
nav: Providers
network: true
overview: 'Wellfred is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Local Services, Costa-Rica, and Experience.


  The Wellfred catalog on APIs.io includes 1 Spectral governance ruleset.


  Wellfred''s developer surface includes documentation, API reference, engineering blog, and 18 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Wellfred API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: wellfred-com-rules
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 21.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.03
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 38.0
    developer_ergonomics: 0.0
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Wellfred Domain Security
  slug: wellfred-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wellfred Vulnerability Disclosure
  slug: wellfred-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wellfred-com
tags:
- Company
- Marketplace
- Local Services
- Costa-Rica
- Experience
website: https://app.wellfred.com/
---
