---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/minerva-project/security/minerva-project-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minerva-project-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.minervaproject.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.minervaproject.com/en/
- group: operate
  title: ''
  type: Support
  url: https://help.minervaproject.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.minervaproject.com/insights
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/minervaproject
- group: start
  title: ''
  type: SignUp
  url: https://forum.minervaproject.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.minervaproject.com/mp-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.minervaproject.com/mp-privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.minervaproject.com/mp-security
- group: design
  href: https://artifacts.apis.io/minerva-project/conformance/minerva-project-conformance.yml
  title: ''
  type: Conformance
  url: conformance/minerva-project-conformance.yml
- group: auth
  href: https://artifacts.apis.io/minerva-project/security/minerva-project-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/minerva-project-trust-center.yml
- group: build
  href: https://artifacts.apis.io/minerva-project/packages/minerva-project-packages.yml
  title: ''
  type: Packages
  url: packages/minerva-project-packages.yml
- group: agent
  href: https://artifacts.apis.io/minerva-project/llms/minerva-project-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minerva-project-llms.txt
- group: commercial
  href: https://artifacts.apis.io/minerva-project/plans/minerva-project-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/minerva-project-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/minerva-project/rate-limits/minerva-project-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/minerva-project-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/minerva-project/terms/minerva-project-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/minerva-project-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/minerva-project/privacy/minerva-project-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/minerva-project-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/minerva-project/compliance/minerva-project-compliance.yml
  title: ''
  type: Attestations
  url: compliance/minerva-project-compliance.yml
- group: other
  href: https://artifacts.apis.io/minerva-project/eligibility/minerva-project-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/minerva-project-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/minerva-project/ai-preferences/minerva-project-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/minerva-project-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/minerva-project/data-license/minerva-project-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/minerva-project-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: Minerva Project ships Forum as an end-user learning platform licensed to partner institutions and reached through a browser behind per-institution SSO — its own sitemap lists no developer, documentation or pricing page, api.minervaproject.com and developer.minervaproject.com do not resolve, and every OpenAPI/GraphQL/MCP/agent-card path probed on minervaproject.com, forum.minervaproject.com and help.minervaproject.com returned 404.
  evidence:
  - status: 404
    url: https://www.minervaproject.com/openapi.json
  - status: 404
    url: https://forum.minervaproject.com/openapi.json
  - status: 404
    url: https://help.minervaproject.com/.well-known/agent-card.json
  - status: 200
    url: https://www.minervaproject.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-08-25'
description: 'Minerva Project is a San Francisco based education company founded in 2012 that partners with universities, secondary schools and corporate academies to redesign their academic programs around active learning, and delivers that redesign on Forum, its own purpose-built synchronous learning platform. Forum runs live seminars for up to hundreds of concurrent learners with breakout groups, shared whiteboards, polls, tagged video recordings, TalkTime engagement analytics, and assessment against explicit learning outcomes. The company also incubated Minerva University and the Minerva Baccalaureate. Minerva Project sells institutional partnerships and a licensed platform, not a developer product: as of this profiling pass it publishes no public API, no developer portal, and no machine-readable contract, and Forum access is provisioned per partner institution behind SSO.'
image: https://cdn.prod.website-files.com/692097cb0554e89f100a2d98/699365f874c8a3ea7bbac155_MinervaProject-home.jpg
layout: provider
modified: '2026-08-25'
name: Minerva Project
nav: Providers
network: true
overview: 'Minerva Project is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Higher Education, and Learning Platform.


  Minerva Project''s developer surface includes documentation, support, engineering blog, signup flow, and 18 more developer resources.'
plans:
- name: Minerva Project Plans Pricing
  plan_count: 0
  slug: minerva-project-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Minerva Project Rate Limits
  slug: minerva-project-rate-limits
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 18.4
      score: 20.0
      weight: 0.15
    base: 24.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 25.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ferpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/minerva-project/minerva-project-2026-09-02T150743.png
security:
- kind: domain-security
  name: Minerva Project Domain Security
  slug: minerva-project-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Minerva Project Vulnerability Disclosure
  slug: minerva-project-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Minerva Project Trust Center
  slug: minerva-project-trust-center
  summary_line: SOC 2 Type II, GDPR, FERPA
slug: minerva-project
tags:
- Company
- Education
- EdTech
- Higher Education
- Learning Platform
- Active Learning
- Virtual Classroom
- Assessment
- Learning Analytics
website: https://www.minervaproject.com/
---
