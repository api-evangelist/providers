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
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.strella.io/
- group: company
  title: ''
  type: Blog
  url: https://www.strella.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.strella.io/changelog
- group: operate
  href: https://artifacts.apis.io/strella/changelog/strella-changelog.yml
  title: Strella product changelog (structured)
  type: ChangeLog
  url: changelog/strella-changelog.yml
- group: start
  title: ''
  type: Login
  url: https://app.strella.io/
- group: operate
  title: ''
  type: Support
  url: https://www.strella.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.strella.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.strella.io/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/strella/trust/0fey4w8vl0bodzyb950vh
- group: auth
  href: https://artifacts.apis.io/strella/security/strella-trust-center.yml
  title: Strella trust center (captured)
  type: TrustCenter
  url: security/strella-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/strella/security/strella-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strella-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/strella/terms/strella-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/strella-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/strella/privacy/strella-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/strella-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/strella/compliance/strella-compliance.yml
  title: ''
  type: Attestations
  url: compliance/strella-compliance.yml
- group: other
  href: https://artifacts.apis.io/strella/eligibility/strella-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/strella-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/strella/ai-preferences/strella-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/strella-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/strella/data-license/strella-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/strella-data-license.yml
created: '2026-07-17'
description: Strella is an AI-powered customer research platform that automates qualitative research at scale. It runs AI-moderated interviews with adaptive questioning, auto-generates discussion guides, recruits participants from an 8M+ global panel or a company's own customers, supports 46+ languages, and synthesizes insights and video highlights within hours instead of weeks. Research types span exploratory research, concept testing, usability testing, market research, and customer journey mapping. Strella is backed by Bessemer Venture Partners. No public developer API or SDK surface is currently published; this profile captures the company identity, security posture, and product changelog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/strella.png
layout: provider
modified: '2026-07-21'
name: Strella
nav: Providers
network: true
overview: 'Strella is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Customer Research, User Research, and Market Research.


  Strella''s developer surface includes engineering blog, changelog, support, and 14 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 17.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.67
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 16.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/strella/strella-2026-09-02T161007.png
security:
- kind: domain-security
  name: Strella Domain Security
  slug: strella-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Strella Trust Center
  slug: strella-trust-center
  summary_line: trust center published
slug: strella
tags:
- Company
- Artificial Intelligence
- Customer Research
- User Research
- Market Research
- Qualitative Research
- AI Interviews
- Insights
website: https://www.strella.io/
---
