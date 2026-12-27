---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer portal providing API access to Yourway Learning platform.
  name: Yourway Learning API
  slug: yourway-learning-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/yourway-learning/vendors/yourway-learning-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/yourway-learning-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/yourway-learning/plans/yourway-learning-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yourway-learning-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/yourway-learning/conformance/yourway-learning-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yourway-learning-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yourway-learning/llms/yourway-learning-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yourway-learning-llms.txt
- group: other
  href: https://artifacts.apis.io/yourway-learning/hosts/yourway-learning-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/yourway-learning-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.yourwaylearning.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.yourwaylearning.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.yourwaylearning.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.yourwaylearning.com/resources/press/
- group: start
  title: ''
  type: Login
  url: https://app.yourwaylearning.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.yourwaylearning.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.yourwaylearning.com/
- group: auth
  href: https://artifacts.apis.io/yourway-learning/security/yourway-learning-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yourway-learning-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.yourwaylearning.com/
coverage:
  checked: '2026-12-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec found on the developer portal.
  evidence:
  - status: 200
    url: https://dev.yourwaylearning.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: Yourway Learning provides AI‑powered tools, activities, and assistants designed to empower K‑12 teachers and district leaders. Their platform offers customizable solutions that automate routine tasks, support instructional coaching, and enhance classroom experiences. Founded by educators and technologists, Yourway combines learning‑science research with modern AI to improve teaching efficiency and student engagement across the United States and Latin America.
image: https://www.yourwaylearning.com/wp-content/uploads/2026/01/ywl-site-image.webp
layout: provider
modified: '2026-12-25'
name: Yourway Learning
nav: Providers
network: true
overview: 'Yourway Learning is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include K-12, Teaching Tools, and District Solutions.


  Yourway Learning''s developer surface includes pricing, engineering blog, documentation, and 11 more developer resources.'
plans:
- name: Yourway Learning Plans Pricing
  plan_count: 3
  slug: yourway-learning-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 22.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.43
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yourway Learning Domain Security
  slug: yourway-learning-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yourway-learning
tags:
- K-12
- Teaching Tools
- District Solutions
website: https://www.yourwaylearning.com/
---
