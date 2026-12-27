---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.joinleland.com
- group: operate
  title: ''
  type: Support
  url: https://www.joinleland.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://intercom.help/leland-help-center/en/
- group: start
  title: ''
  type: SignUp
  url: https://www.joinleland.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.joinleland.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinleland.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinleland.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/leland/security/leland-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leland-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/leland/llms/leland-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leland-llms.txt
- group: commercial
  href: https://artifacts.apis.io/leland/terms/leland-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leland-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leland/privacy/leland-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leland-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leland/eligibility/leland-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leland-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/leland/ai-preferences/leland-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/leland-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/leland/data-license/leland-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leland-data-license.yml
created: '2026-07-17'
description: Leland is a marketplace for ambitious people to access the coaching, classes, and community they need to reach career and educational goals. It connects individuals with vetted 1-on-1 coaches across MBA and college admissions, management consulting, investment banking, private equity, product management, law, medicine, and executive and career development, and sells structured live programs, bootcamps, and test prep for the GMAT, GRE, LSAT, MCAT, SAT, and ACT. Leland+ is a subscription content library of video guides, essay and resume examples, templates, and expert-built AI tools. For organizations Leland offers AI-native talent training, agentic workflow deployment, recruiting, and outplacement, plus university and HR partnerships. Leland publishes no public API or developer portal as of 2026-07-19.
image: https://www.joinleland.com/images/leland-og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.joinleland.com over HTTP.
  name: Leland MCP Server
  slug: leland
modified: '2026-07-19'
name: Leland
nav: Providers
network: true
overview: 'Leland is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Coaching, Career Development, and Admissions.


  Leland''s developer surface includes support, signup flow, and 12 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 18.4
      score: 7.9
      weight: 0.15
    base: 15.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.72
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leland/leland-2026-10-11T110402.png
security:
- kind: domain-security
  name: Leland Domain Security
  slug: leland-domain-security
  summary_line: TLSv1.3 · DMARC
slug: leland
tags:
- Company
- Education
- Coaching
- Career Development
- Admissions
- Test Preparation
- Marketplace
- E-Learning
- Talent
- Artificial Intelligence
website: https://www.joinleland.com
---
