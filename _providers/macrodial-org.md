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
  band: human-only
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MacroDial Agentic Access
  operation_count: 1
  slug: macrodial-org-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Public and authenticated APIs for the MacroDial macro-economic conditions research and education platform.
  name: MacroDial API
  slug: macrodial-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/macrodial-org/agentic-access/macrodial-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/macrodial-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/macrodial-org/rules/macrodial-org-rules.yml
  title: ''
  type: Spectral
  url: rules/macrodial-org-rules.yml
- group: design
  href: https://artifacts.apis.io/macrodial-org/vocabulary/macrodial-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/macrodial-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/macrodial-org/errors/macrodial-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/macrodial-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/macrodial-org/conformance/macrodial-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/macrodial-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/macrodial-org/llms/macrodial-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/macrodial-org-llms.txt
- group: other
  href: https://artifacts.apis.io/macrodial-org/hosts/macrodial-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/macrodial-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/macrodial-org/vendors/macrodial-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/macrodial-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/macrodial-org/security/macrodial-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macrodial-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://macrodial.org/
- group: docs
  title: ''
  type: Documentation
  url: https://macrodial.org/ai-resources
- group: docs
  title: ''
  type: APIReference
  url: https://macrodial.org/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://macrodial.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://macrodial.org/terms
- group: operate
  title: ''
  type: Contact
  url: https://macrodial.org/contact
created: '2026-12-02'
description: MacroDial is a free macro‑economic conditions research and education platform that provides a daily composite score, seven analytical modules, and source‑linked factor guides. It aggregates public macro data into a clear brief for market observers, risk monitors, and independent analysts, offering free anonymous access without requiring an account.
image: https://macrodial.org/og-image.png?v=20260811-minimal
layout: provider
modified: '2026-12-02'
name: MacroDial
nav: Providers
network: true
overview: 'MacroDial is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Macroeconomics, Data Analytics, Education, and Market Research.


  The MacroDial catalog on APIs.io includes 1 Spectral governance ruleset.


  MacroDial''s developer surface includes documentation, API reference, and 13 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: MacroDial API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: macrodial-org-rules
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 18.4
      score: 12.0
      weight: 0.15
    base: 15.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.77
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/macrodial-org/macrodial-org-2026-12-08T225712.png
security:
- kind: domain-security
  name: MacroDial Domain Security
  slug: macrodial-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: macrodial-org
tags:
- Macroeconomics
- Data Analytics
- Education
- Market Research
website: https://macrodial.org/
---
