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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is not publicly machine‑readable; the provider offers courses via website.
  name: AI PhD API
  slug: ai-phd-api
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/ai-phd-com/changelog/ai-phd-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ai-phd-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/ai-phd-com/security/ai-phd-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ai-phd-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/ai-phd-com/llms/ai-phd-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ai-phd-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/ai-phd-com/well-known/ai-phd-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ai-phd-com-security.txt
- group: agent
  href: https://artifacts.apis.io/ai-phd-com/well-known/ai-phd-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ai-phd-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ai-phd-com/hosts/ai-phd-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ai-phd-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ai-phd-com/vendors/ai-phd-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ai-phd-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ai-phd.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ai-phd.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://ai-phd.com/changelog
- group: auth
  href: https://artifacts.apis.io/ai-phd-com/security/ai-phd-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ai-phd-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ai-phd-com/security/ai-phd-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ai-phd-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ai-phd.com/
- group: commercial
  href: https://artifacts.apis.io/ai-phd-com/terms/ai-phd-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ai-phd-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ai-phd-com/privacy/ai-phd-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ai-phd-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ai-phd-com/eligibility/ai-phd-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ai-phd-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ai-phd-com/ai-preferences/ai-phd-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ai-phd-com-ai-preferences.yml
coverage:
  checked: '2026-11-01'
  detail: Provider's documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://ai-phd.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: AI PhD offers AI education through a series of beginner-friendly courses and learning paths. It provides live AI‑instructed lessons, a single‑payment model, and a growing catalog of topics covering prompt engineering, AI agents, and automation. The platform aims to make AI accessible without subscriptions, delivering up‑to‑date content and hands‑on projects for learners at any level.
image: https://ai-phd.com/brand/ai-phd/og.png
layout: provider
modified: '2026-11-01'
name: AI PhD
nav: Providers
network: true
overview: 'AI PhD is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Artificial Intelligence, Courses, Learning, and Platform.


  AI PhD''s developer surface includes changelog and 16 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 18.4
      score: 25.5
      weight: 0.15
    base: 16.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.62
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ai-phd-com/ai-phd-com-2026-12-08T092014.png
security:
- kind: domain-security
  name: AI PhD Domain Security
  slug: ai-phd-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AI PhD Vulnerability Disclosure
  slug: ai-phd-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ai-phd-com
tags:
- Education
- Artificial Intelligence
- Courses
- Learning
- Platform
website: https://ai-phd.com/
---
