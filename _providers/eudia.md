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
  url: https://eudia.com/
- group: company
  title: ''
  type: About
  url: https://eudia.com/about
- group: company
  title: ''
  type: Blog
  url: https://eudia.com/blog
- group: build
  title: ''
  type: Integrations
  url: https://eudia.com/integrations
- group: operate
  title: ''
  type: Support
  url: https://eudia.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eudia.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eudia.com/legal/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.eudia.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.eudia.com/
- group: auth
  href: https://artifacts.apis.io/eudia/security/eudia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/eudia-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/eudia/security/eudia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eudia-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/eudia/llms/eudia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eudia-llms.txt
- group: commercial
  href: https://artifacts.apis.io/eudia/terms/eudia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eudia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eudia/privacy/eudia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eudia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eudia/eligibility/eudia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/eudia-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/eudia/ai-preferences/eudia-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eudia-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eudia/data-license/eudia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eudia-data-license.yml
created: '2026-07-17'
description: Eudia is an enterprise augmented-intelligence platform for in-house legal, compliance, and procurement teams at large organizations and government agencies. Its "Enterprise Brain" ingests a company's contracts, policies, precedents, and prior decisions and codifies the judgment of its legal experts into governed AI workflows, while "Expert Digital Twins" let business teams self-serve governed legal guidance without direct attorney involvement. Products span compliance automation, contracting, decision self-service, mergers and acquisitions, and litigation support, with connectors into Microsoft, Google Drive, SharePoint, Box, Salesforce, DocuSign, OnIt, and LinkSquares. Founded in 2023 and headquartered in Palo Alto, California, Eudia raised a Series A of up to $105M led by General Catalyst with Sierra Ventures, Floodgate, and Defy Partners. It does not currently publish a public developer API; this profile tracks its identity, trust, and security posture.
image: https://framerusercontent.com/assets/6v5LtBM4ApMA5ApTuarA8oaZok0.jpg
layout: provider
modified: '2026-07-19'
name: Eudia
nav: Providers
network: true
overview: 'Eudia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Artificial Intelligence, and Augmented Intelligence.


  Eudia''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 15.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.76
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eudia/eudia-2026-07-25T213658.png
security:
- kind: domain-security
  name: Eudia Domain Security
  slug: eudia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Eudia Trust Center
  slug: eudia-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, ISO/IEC 42001:2023, GDPR
slug: eudia
tags:
- Company
- Legal
- Legal Tech
- Artificial Intelligence
- Augmented Intelligence
- Compliance
- Contract Management
- Enterprise Software
website: https://eudia.com/
---
