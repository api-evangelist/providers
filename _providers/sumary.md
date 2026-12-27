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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://sumary.com/
- group: start
  title: ''
  type: Login
  url: https://app.sumary.com/auth/signin
- group: company
  title: ''
  type: Blog
  url: https://sumary.com/news
- group: operate
  title: ''
  type: Support
  url: mailto:bs@sumary.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sumary.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sumary.com/pages/terms-of-service
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sumary.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sumary.com/
- group: auth
  href: https://artifacts.apis.io/sumary/security/sumary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sumary-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sumary/llms/sumary-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sumary-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sumary/terms/sumary-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sumary-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sumary/privacy/sumary-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sumary-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sumary/compliance/sumary-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sumary-compliance.yml
- group: other
  href: https://artifacts.apis.io/sumary/eligibility/sumary-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sumary-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sumary/data-license/sumary-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sumary-data-license.yml
created: '2026-07-17'
description: Sumary is a Denmark-based fintech building an AI-native workflow engine for finance and accounting teams. Its platform layers autonomous accounting agents, anomaly detection, and on-demand reporting over a company's existing accounting systems — automating reconciliations and variance explanations, validating transactions to catch errors and potential fraud, and generating management reports, margin analyses, and cost breakdowns for bookkeepers, controllers, CFOs, and finance leaders. The company raised a $4.2M (27M DKK) pre-seed round led by byFounders with participation from Partech and Tenity. No public API, developer portal, or OpenAPI surface has been located; this profile captures the company's web, trust, and domain-security surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sumary.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sumary.com over HTTP.
  name: Sumary MCP Server
  slug: sumary
modified: '2026-07-21'
name: Sumary
nav: Providers
network: true
overview: 'Sumary is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Accounting, and Automation.


  Sumary''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.14
      facet: regulatory
      mean: 15.1
      score: 14.2
      weight: 0.15
    base: 17.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.32
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 17.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sumary/sumary-2026-09-02T161115.png
security:
- kind: domain-security
  name: Sumary Domain Security
  slug: sumary-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Sumary Trust Center
  slug: sumary-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR
slug: sumary
tags:
- Company
- Financial Services
- Fintech
- Accounting
- Automation
- Artificial Intelligence
- Anomaly Detection
- Denmark
website: https://sumary.com/
---
