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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Selfscore API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Selfscore API
  slug: selfscore-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/selfscore/rules/selfscore-rules.yml
  title: ''
  type: Spectral
  url: rules/selfscore-rules.yml
- group: design
  href: https://artifacts.apis.io/selfscore/vocabulary/selfscore-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/selfscore-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/selfscore/conformance/selfscore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/selfscore-conformance.yml
- group: agent
  href: https://artifacts.apis.io/selfscore/llms/selfscore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/selfscore-llms.txt
- group: other
  href: https://artifacts.apis.io/selfscore/hosts/selfscore-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/selfscore-hosts.yml
- group: other
  href: https://artifacts.apis.io/selfscore/vendors/selfscore-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/selfscore-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.selfscore.net/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.selfscore.net/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://www.selfscore.net/auth/signin/
- group: company
  title: ''
  type: Blog
  url: https://www.selfscore.net/blog/newsletter-edition-2/
- group: auth
  href: https://artifacts.apis.io/selfscore/security/selfscore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/selfscore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.selfscore.net
coverage:
  checked: '2026-12-21'
  detail: OpenAPI spec URLs on api.selfscore.net and staging-api.selfscore.net returned 404, indicating no machine‑readable contract is published.
  evidence:
  - status: 404
    url: https://api.selfscore.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Selfscore provides a personal development platform that helps individuals discover their happiness, purpose, and self-awareness through a series of scientifically‑backed assessments and interactive tools. Users can take a comprehensive self‑score test, receive detailed insights into their personality traits, strengths, and areas for growth, and access curated resources to support personal development journeys. The service emphasizes data‑driven feedback and privacy‑focused handling of user results, aiming to empower people to make informed decisions about their wellbeing and life direction.
image: https://www.selfscore.net/images/logos/LogoWithText.png
layout: provider
modified: '2026-12-21'
name: Selfscore
nav: Providers
network: true
overview: 'Selfscore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Personal Development, Self-improvement, Assessment, Wellness, and Psychology.


  The Selfscore catalog on APIs.io includes 1 Spectral governance ruleset.


  Selfscore''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Selfscore API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: selfscore-rules
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 17.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.45
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Selfscore Domain Security
  slug: selfscore-domain-security
  summary_line: TLSv1.3 · DMARC
slug: selfscore
tags:
- Personal Development
- Self-improvement
- Assessment
- Wellness
- Psychology
website: https://www.selfscore.net
---
