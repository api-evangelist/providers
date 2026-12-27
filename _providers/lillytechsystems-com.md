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
- description: AI School curriculum API providing tracks, courses, and search.
  name: AI School Curriculum API
  slug: ai-school-curriculum-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/lillytechsystems-com/well-known/lillytechsystems-com-manymind-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lillytechsystems-com-manymind-security.txt
- group: auth
  title: ''
  type: Security
  url: https://manymind.me/privacy/
- group: agent
  href: https://artifacts.apis.io/lillytechsystems-com/llms/lillytechsystems-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lillytechsystems-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lillytechsystems-com/well-known/lillytechsystems-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lillytechsystems-com-security.txt
- group: agent
  href: https://artifacts.apis.io/lillytechsystems-com/well-known/lillytechsystems-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lillytechsystems-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lillytechsystems-com/hosts/lillytechsystems-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lillytechsystems-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lillytechsystems.com/ai-school/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lillytechsystems.com/ai-school/privacy-policy.html
- group: docs
  title: ''
  type: Documentation
  url: https://lillytechsystems.com/ai-school/guides/claude-api-costs.html
- group: auth
  href: https://artifacts.apis.io/lillytechsystems-com/security/lillytechsystems-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lillytechsystems-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lillytechsystems-com/security/lillytechsystems-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lillytechsystems-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lillytechsystems.com/
coverage:
  checked: '2026-11-17'
  detail: API documentation is served as JSON index pages without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://lillytechsystems.com/ai-school/api/v1/index.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Lilly Tech Systems, LLC provides AI‑powered software solutions and IT consulting services. Their offerings include AI School, SiteXure, RedactPro, LetterGen Pro, SocialScribe, a Restaurant Suite, and the Seekly search platform, all aimed at boosting productivity and learning. The company emphasizes AI transformation, legacy modernization, managed services, and staff augmentation for businesses seeking innovative technology integration.
image: https://lillytechsystems.com/og-image.png
layout: provider
modified: '2026-11-16'
name: Lilly Tech Systems, LLC
nav: Providers
network: true
overview: 'Lilly Tech Systems, LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, IT Services, Consulting, Software, and Education.


  Lilly Tech Systems, LLC''s developer surface includes documentation and 11 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 18.4
      score: 20.3
      weight: 0.15
    base: 14.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lillytechsystems-com/lillytechsystems-com-2026-12-08T224725.png
security:
- kind: domain-security
  name: Lilly Tech Systems, LLC Domain Security
  slug: lillytechsystems-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lilly Tech Systems, LLC Vulnerability Disclosure
  slug: lillytechsystems-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lillytechsystems-com
tags:
- Artificial Intelligence
- IT Services
- Consulting
- Software
- Education
website: https://lillytechsystems.com/
---
