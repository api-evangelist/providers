---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/hey-telo/plans/hey-telo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hey-telo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hey-telo/rules/hey-telo-rules.yml
  title: ''
  type: Spectral
  url: rules/hey-telo-rules.yml
- group: design
  href: https://artifacts.apis.io/hey-telo/json-ld/hey-telo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hey-telo-context.jsonld
- group: design
  href: https://artifacts.apis.io/hey-telo/vocabulary/hey-telo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hey-telo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hey-telo/data-model/hey-telo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hey-telo-data-model.yml
- group: design
  href: https://artifacts.apis.io/hey-telo/errors/hey-telo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hey-telo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hey-telo/conformance/hey-telo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hey-telo-conformance.yml
- group: other
  href: https://artifacts.apis.io/hey-telo/hosts/hey-telo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hey-telo-hosts.yml
- group: build
  href: https://artifacts.apis.io/hey-telo/integrations/hey-telo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hey-telo-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/hey-telo/security/hey-telo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hey-telo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heytelo.com
- group: company
  title: ''
  type: Blog
  url: https://www.heytelo.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.heytelo.com/preise
- group: operate
  title: ''
  type: Support
  url: https://www.heytelo.com/kontakt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.heytelo.com/agbs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heytelo.com/datenschutz
- group: other
  title: ''
  type: Imprint
  url: https://www.heytelo.com/impressum
- group: company
  title: ''
  type: Careers
  url: https://www.heytelo.com/karriere
- group: start
  title: ''
  type: Login
  url: https://app.heytelo.com/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://app.heytelo.com/sign-up
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heytelo
- group: other
  title: ''
  type: Email
  url: mailto:info@heytelo.com
created: '2026-12-16'
description: Hey Telo is a Munich-based telephone AI for German building-services trades (SHK plumbing/heating and electrical contractors), operated by Admyral Technologies GmbH and backed by Y Combinator (W25). Its AI agent answers incoming calls 24/7, schedules appointments and writes captured job data into trade software such as pds, KWP, mfr and Labelwin, with further use cases for e-mail triage, quote pre-qualification, customer service and field-service route optimisation. No public developer API or API documentation was found on its site.
image: https://framerusercontent.com/images/3fpC22wziOGkTN6NGj14rKJwdcM.jpg
jsonld:
- class_count: 5
  name: Hey Telo Context
  property_count: 20
  slug: hey-telo-context
layout: provider
modified: '2026-12-16'
name: Hey Telo
nav: Providers
network: true
overview: 'Hey Telo publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice AI, Telephony, and Trade.


  The Hey Telo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hey Telo''s developer surface includes engineering blog, pricing, support, signup flow, and 18 more developer resources.'
plans:
- name: Hey Telo Plans Pricing
  plan_count: 1
  slug: hey-telo-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Hey Telo Rate Limits
  slug: hey-telo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Hey Telo API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 1
  slug: hey-telo-rules
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 17.9
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.24
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.8
    catalog_earned_first_party: 8.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -6.3
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: falling
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Hey Telo Domain Security
  slug: hey-telo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hey-telo
tags:
- Company
- Artificial Intelligence
- Voice AI
- Telephony
- Trade
- Field Service Management
- Germany
website: https://www.heytelo.com
---
