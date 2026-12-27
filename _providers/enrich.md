---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/enrich/security/enrich-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enrich-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinenrich.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.joinenrich.com/apply
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinenrich.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinenrich.com/privacy
- group: commercial
  href: https://artifacts.apis.io/enrich/terms/enrich-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enrich-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enrich/privacy/enrich-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enrich-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enrich/eligibility/enrich-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enrich-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/enrich/ai-preferences/enrich-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/enrich-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/enrich/data-license/enrich-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/enrich-data-license.yml
created: '2026-07-17'
description: Enrich is a private, invite-only membership network for senior technology leaders — VPs, Directors, and CXOs from companies including Google, Slack, Anthropic, and OpenAI. It runs peer-led conversations with executive coaching, curated small-group and monthly in-person dinners, expert-led operator discussions, topic-based peer groups (organizational design, career transitions), and a private Slack community for real-time peer advice. Backed by Bloomberg Beta and Cowboy Ventures, and added to the API Evangelist network as a VC-portfolio lead. Enrich publishes no public developer API, SDK, or API documentation surface — it is a community/membership product, not an API provider.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enrich.png
layout: provider
modified: '2026-07-19'
name: enrich
nav: Providers
network: true
overview: 'enrich is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Membership Network, Executive Community, Professional Development, and Networking.


  enrich''s developer surface includes signup flow and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enrich/enrich-2026-07-25T213418.png
security:
- kind: domain-security
  name: enrich Domain Security
  slug: enrich-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enrich
tags:
- Company
- Membership Network
- Executive Community
- Professional Development
- Networking
- Technology Leaders
website: https://www.joinenrich.com/
---
