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
    mcp_server: verified
    mcp_tool_quality: three_quarters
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.legalos.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.legalos.ai/blog
- group: start
  title: ''
  type: Login
  url: https://app.legalos.ai
- group: operate
  title: ''
  type: Support
  url: https://www.legalos.ai/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.legalos.ai/terms-of-service-legalos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.legalos.ai/privacy
- group: company
  title: ''
  type: About
  url: https://www.legalos.ai/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.legalos.ai/careers
- group: auth
  title: ''
  type: Compliance
  url: https://www.legalos.ai/
- group: design
  href: https://artifacts.apis.io/legalos/conformance/legalos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/legalos-conformance.yml
- group: agent
  href: https://artifacts.apis.io/legalos/well-known/legalos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/legalos-well-known.yml
- group: auth
  href: https://artifacts.apis.io/legalos/security/legalos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legalos-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/legalos/llms/legalos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/legalos-llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://x.com/legalosai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/legalosai/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/legalosai/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/legalosai
- group: commercial
  href: https://artifacts.apis.io/legalos/terms/legalos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/legalos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/legalos/privacy/legalos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/legalos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/legalos/eligibility/legalos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/legalos-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/legalos/ai-preferences/legalos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/legalos-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/legalos/data-license/legalos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/legalos-data-license.yml
created: '2026-07-17'
description: LegalOS is an AI-native U.S. immigration law practice based in San Francisco and backed by Y Combinator (Winter 2026 batch). Founded by Matthew Asir (CEO), Rachel Asir (COO) and Claire Jutabha (CTO), the company pairs proprietary legal software with licensed immigration attorneys to prepare employment-based visa and green-card petitions — H-1B, L-1A, L-1B, O-1 and TN visas, plus EB-1A, EB-1C and EB-2 NIW green cards. AI agents draft petition narratives, assemble supporting evidence and anticipate USCIS objections, with every filing reviewed by a licensed attorney before submission. LegalOS is delivered as a service through a customer web application at app.legalos.ai; as of this profile it publishes no public developer API, SDKs, developer portal or machine-readable API artifacts.
image: https://cdn.prod.website-files.com/667d1a68c2779a28ef89b338/697dc2de49d014db1c617fe9_OG%201.webp
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.legalos.ai over HTTP; 18 tools listed.
  name: LegalOS MCP Server
  slug: legalos
modified: '2026-07-19'
name: LegalOS
nav: Providers
network: true
overview: 'LegalOS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Immigration, and Artificial Intelligence.


  LegalOS''s developer surface includes engineering blog, support, and 20 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 19.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.57
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/legalos/legalos-2026-07-25T224828.png
security:
- kind: domain-security
  name: LegalOS Domain Security
  slug: legalos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: legalos
tags:
- Company
- Legal
- Legal Tech
- Immigration
- Artificial Intelligence
- Professional Services
- Visa
- Compliance
website: https://www.legalos.ai/
---
