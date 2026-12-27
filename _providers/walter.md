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
  type: Blog
  url: https://www.walter.one/blog/
- group: auth
  href: https://artifacts.apis.io/walter/security/walter-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/walter-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.walter.one/#compliance
- group: auth
  href: https://artifacts.apis.io/walter/security/walter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walter-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/walter/llms/walter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/walter-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.walter.one
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.walter.one/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.walter.one/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/waltertechnologies/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/walterindustry
- group: commercial
  href: https://artifacts.apis.io/walter/terms/walter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/walter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/walter/privacy/walter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/walter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/walter/eligibility/walter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/walter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/walter/ai-preferences/walter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/walter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/walter/data-license/walter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/walter-data-license.yml
created: '2026-07-17'
description: 'Walter is a San Francisco-based Y Combinator (Spring 2026) startup building an AI employee for the manufacturing back office. Founded in 2026 by Nikolas Keller (CEO) and Lukas Postulka (CTO), Walter logs into the enterprise systems a company already runs on — SAP, Oracle NetSuite, Microsoft Dynamics 365, Teams, Outlook and Gmail — the way a new hire would, and takes over manual paperwork: reading sales orders and purchase orders from emails and PDFs, capturing and validating the data, cross-checking it against the ERP, ordering from suppliers and catching pricing errors before they ship. It uses a purpose-built document-understanding model (rather than legacy template OCR) that supports 270+ languages and reaches 90%+ accuracy after minimal training, cutting an order that used to take 15 minutes down to about one. Walter requires no integration project and no rip-and-replace, operating the same screens the team already uses. It is an early-stage company with no public API,
  developer program, SDKs or documentation; this profile captures its public identity and security posture for the API Evangelist network.'
image: https://www.walter.one/public/walter_favicon.png
layout: provider
modified: '2026-10-06'
name: Walter
nav: Providers
network: true
overview: 'Walter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Manufacturing, and ERP.


  Walter''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.86
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/walter/walter-2026-09-02T170420.png
security:
- kind: domain-security
  name: Walter Domain Security
  slug: walter-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Walter Trust Center
  slug: walter-trust-center
  summary_line: trust center published
slug: walter
tags:
- Company
- Artificial Intelligence
- AI Agents
- Manufacturing
- ERP
- Automation
- Document Processing
- Procurement
- Y Combinator
website: https://www.walter.one
---
