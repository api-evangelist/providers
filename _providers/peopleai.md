---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.people.ai/'', ''status'': 301, ''note'': ''declared website redirects to https://www.backstory.ai/ — a different registrable domain (people.ai -> backstory.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.people.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.people.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.people.ai/about-us/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.people.ai/terms-and-conditions-eusa-10-17-17
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.people.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://app.people.ai/login/
- group: auth
  title: People.ai Trust & Security
  type: TrustCenter
  url: https://www.people.ai/product/trust-security
- group: auth
  title: ''
  type: Compliance
  url: https://www.people.ai/product/trust-security
- group: build
  title: ''
  type: Integrations
  url: https://www.people.ai/product/partners-integrations
- group: agent
  href: https://artifacts.apis.io/peopleai/llms/peopleai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/peopleai-llms.txt
- group: auth
  href: https://artifacts.apis.io/peopleai/security/peopleai-trust-center.yml
  title: Trust Center artifact
  type: TrustCenter
  url: security/peopleai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/peopleai/security/peopleai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peopleai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/peopleai/well-known/peopleai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/peopleai-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/peopleai/terms/peopleai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/peopleai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/peopleai/privacy/peopleai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/peopleai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/peopleai/compliance/peopleai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/peopleai-compliance.yml
- group: other
  href: https://artifacts.apis.io/peopleai/eligibility/peopleai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/peopleai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/peopleai/ai-preferences/peopleai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/peopleai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/peopleai/data-license/peopleai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/peopleai-data-license.yml
created: '2026-07-17'
description: People.ai is an AI-powered revenue intelligence platform for enterprise sales teams. It automatically captures sales activity and contact data from email, calendar, and meetings, matches it into CRM systems like Salesforce and Microsoft Dynamics 365, and delivers AI-driven forecasting, opportunity management, account execution, and engagement forensics to improve pipeline visibility and drive predictable revenue growth. People.ai integrates with Salesforce, Microsoft, Oracle, Slack, Zoom, Webex, 6sense, and ZoomInfo. It is delivered as an enterprise SaaS product and does not publish a public developer API; its trust and security posture is documented with SOC 2, ISO 27001, ISO 27017, GDPR, and CSA STAR. As of 2026 People.ai has rebranded to Backstory (www.people.ai now 301-redirects to www.backstory.ai); the product login remains at app.people.ai.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/peopleai.png
layout: provider
modified: '2026-07-20'
name: People.ai
nav: Providers
network: true
overview: 'People.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Revenue Intelligence, Sales, Artificial Intelligence, and CRM.


  People.ai''s developer surface includes engineering blog, support, and 17 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 18.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.89
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peopleai/peopleai-2026-09-02T151010.png
security:
- kind: domain-security
  name: People.ai Domain Security
  slug: peopleai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: People.ai Trust Center
  slug: peopleai-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, GDPR, CSA STAR
slug: peopleai
tags:
- Company
- Revenue Intelligence
- Sales
- Artificial Intelligence
- CRM
- Sales Automation
- Forecasting
- Enterprise
website: https://www.people.ai/
---
