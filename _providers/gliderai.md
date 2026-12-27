---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 4.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Glider AI provides AI‑powered interviewing, skills testing, and identity verification APIs as described on their website.
  name: Glider AI API
  slug: glider-ai-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/gliderai/authentication/gliderai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gliderai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/gliderai/llms/gliderai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gliderai-llms.txt
- group: other
  href: https://artifacts.apis.io/gliderai/hosts/gliderai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gliderai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gliderai/vendors/gliderai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gliderai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glider.ai/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://glider.ai/registered-nurse-job-description
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glider.ai/privacy-aws
- group: company
  title: ''
  type: Blog
  url: https://glider.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://glider.ai/job-description/hr-onboarding-manager-job-description
- group: auth
  href: https://artifacts.apis.io/gliderai/security/gliderai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gliderai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glider.ai
created: '2026-12-02'
description: Glider AI provides AI-powered interviewing, skills testing, and identity verification solutions for enterprises. Their platform enables automated candidate assessments, video interviews, coding simulations, and fraud prevention through AI-driven proctoring and ID verification. Integrated with Findem, Glider AI helps hiring teams streamline recruitment, evaluate technical and behavioral competencies, and ensure candidate authenticity at scale.
image: https://glider.ai/assets/shared/meta/og-default.jpg
layout: provider
modified: '2026-12-02'
name: Glider AI
nav: Providers
network: true
overview: 'Glider AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Recruiting, Skills Assessment, Identity Verification, and Enterprise.


  Glider AI''s developer surface includes authentication, signup flow, engineering blog, getting-started guide, and 7 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gliderai/gliderai-2026-12-08T212503.png
security:
- kind: authentication
  name: Glider AI Authentication
  slug: gliderai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Glider AI Domain Security
  slug: gliderai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gliderai
tags:
- Artificial Intelligence
- Recruiting
- Skills Assessment
- Identity Verification
- Enterprise
website: https://glider.ai
---
