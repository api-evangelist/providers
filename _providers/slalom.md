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
- group: auth
  href: https://artifacts.apis.io/slalom/security/slalom-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/slalom-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/slalom/security/slalom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slalom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.slalom.com/us/en
- group: company
  title: ''
  type: Blog
  url: https://www.slalom.com/us/en/insights
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/slalombuild
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.slalom.com/us/en/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.slalom.com/us/en/legal/privacy-policy
- group: agent
  href: https://artifacts.apis.io/slalom/llms/slalom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slalom-llms.txt
- group: agent
  href: https://artifacts.apis.io/slalom/well-known/slalom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slalom-well-known.yml
- group: auth
  href: https://artifacts.apis.io/slalom/well-known/slalom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slalom-security.txt
- group: auth
  href: https://artifacts.apis.io/slalom/security/slalom-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/slalom-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/slalom/packages/slalom-packages.yml
  title: ''
  type: Packages
  url: packages/slalom-packages.yml
- group: commercial
  href: https://artifacts.apis.io/slalom/terms/slalom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/slalom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/slalom/privacy/slalom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/slalom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/slalom/eligibility/slalom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/slalom-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/slalom/ai-preferences/slalom-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/slalom-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/slalom/data-license/slalom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/slalom-data-license.yml
coverage:
  checked: '2026-08-28'
  detail: 'Slalom is a consulting firm that sells engagements, not software products: its 705-page US sitemap contains no developer, API, or documentation section, and no OpenAPI, GraphQL, MCP or agent-card probe hit on either www.slalom.com or www.slalombuild.com.'
  evidence:
  - status: 404
    url: https://www.slalom.com/openapi.json
  - status: 404
    url: https://www.slalom.com/.well-known/api-catalog
  - status: 404
    url: https://www.slalombuild.com/openapi.json
  - status: 200
    url: https://www.slalom.com/content/slalom.sitemap.us-sitemap.xml
  - status: 200
    url: https://www.slalom.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-28'
description: Slalom is a global business and technology consulting firm headquartered in Seattle, Washington, founded in 2001 and privately held, with roughly 12,000 employees across dozens of markets in North America, Europe, Asia and Australia. The firm delivers strategy, artificial intelligence, data, cloud and engineering, customer experience, legacy modernization, digital product building, and privacy and security consulting, and operates the Slalom Build brand for custom software, data platform and product engineering work. Slalom is a delivery partner for Microsoft, AWS, Salesforce, Google Cloud, Adobe and NVIDIA. It sells consulting engagements rather than software, and publishes no public developer program, API reference or machine-readable API contract; the machine-readable surface it does publish is an llms.txt at its marketing root and a security.txt on the Slalom Build site.
image: https://www.slalom.com/content/dam/slalom/global-assets/Slalom_OG_Image.png
layout: provider
modified: '2026-08-28'
name: Slalom
nav: Providers
network: true
overview: 'Slalom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Professional Services, Technology Consulting, and Artificial Intelligence.


  Slalom''s developer surface includes engineering blog and 16 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 15.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.09
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 16.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/slalom/slalom-2026-09-02T155829.png
security:
- kind: domain-security
  name: Slalom Domain Security
  slug: slalom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Slalom Vulnerability Disclosure
  slug: slalom-vulnerability-disclosure
  summary_line: contact published
slug: slalom
tags:
- Company
- Consulting
- Professional Services
- Technology Consulting
- Artificial Intelligence
- Cloud
- Data
- Digital Transformation
- Systems Integration
website: https://www.slalom.com/us/en
---
