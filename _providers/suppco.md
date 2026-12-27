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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 34.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://supp.co/articles
- group: other
  title: Function Health
  type: ParentCompany
  url: https://apis.io/providers/function-health/
- group: auth
  href: https://artifacts.apis.io/suppco/well-known/suppco-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/suppco-security.txt
- group: agent
  href: https://artifacts.apis.io/suppco/well-known/suppco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/suppco-well-known.yml
- group: auth
  href: https://artifacts.apis.io/suppco/security/suppco-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/suppco-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://supp.co/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/suppco/security/suppco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suppco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://supp.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supp.co/about/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supp.co/about/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@supp.co
- group: commercial
  href: https://artifacts.apis.io/suppco/terms/suppco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/suppco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/suppco/privacy/suppco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/suppco-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/suppco/eligibility/suppco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/suppco-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/suppco/ai-preferences/suppco-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/suppco-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/suppco/data-license/suppco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/suppco-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://supp.co/.well-known/agent-skills/index.json
created: '2026-07-17'
description: SuppCo is a consumer supplement tracking and optimization platform, describing itself as the world's first real supplement tracker and optimizer. Its iOS and Android app lets people log their supplement stack and get a personalized StackScore across quality, dosing, goal coverage, and nutrient levels, plus a TrustScore that rates products on 29 attributes. It is backed by a database of 160,000+ products, 20,000+ research studies, and 80+ expert protocols from functional-medicine practitioners. SuppCo is in open beta (free, with an optional Pro tier) and was acquired by Function Health. No public developer API, OpenAPI, or developer portal is currently published; this profile captures its public web, security, and legal surface. Surfaced as a portfolio company of Union Square Ventures.
image: https://supp.co/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at api.supp.co over HTTP; 30 tools listed.
  name: SuppCo MCP Server
  slug: suppco
modified: '2026-10-06'
name: SuppCo
nav: Providers
network: true
overview: 'SuppCo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Supplements, Health, Wellness, and Nutrition.


  SuppCo''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 16.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.93
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 58.3
    operational_transparency: 9.5
  previous_composite: 16.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/suppco/suppco-2026-09-02T161300.png
security:
- kind: domain-security
  name: SuppCo Domain Security
  slug: suppco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SuppCo Vulnerability Disclosure
  slug: suppco-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: suppco
tags:
- Company
- Supplements
- Health
- Wellness
- Nutrition
- Consumer App
- Mobile
- Health Data
website: https://supp.co
---
