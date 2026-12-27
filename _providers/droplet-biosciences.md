---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The WordPress core REST API served from the company''s marketing site. It is live, anonymous for published content, and self-describing: the discovery document at /wp-json/ lists 472 routes across 19 n'
  name: Droplet Biosciences WordPress REST API
  slug: droplet-biosciences-wordpress-rest-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://dropletbiosci.com/
- group: company
  title: ''
  type: About
  url: https://dropletbiosci.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://dropletbiosci.com/contact/
- group: other
  title: ''
  type: Team
  url: https://dropletbiosci.com/about/
- group: company
  title: ''
  type: Careers
  url: https://dropletbiosci.com/careers/
- group: company
  title: ''
  type: Press
  url: https://dropletbiosci.com/press-releases/
- group: company
  title: ''
  type: BlogRSS
  url: https://dropletbiosci.com/press-releases/feed/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dropletbiosci.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dropletbiosci.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://dropletbiosci.com/certificates-licenses/
- group: agent
  href: https://artifacts.apis.io/droplet-biosciences/mcp/droplet-biosciences-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/droplet-biosciences-mcp.yml
- group: auth
  href: https://artifacts.apis.io/droplet-biosciences/authentication/droplet-biosciences-authentication.yml
  title: ''
  type: Authentication
  url: authentication/droplet-biosciences-authentication.yml
- group: auth
  href: https://artifacts.apis.io/droplet-biosciences/scopes/droplet-biosciences-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/droplet-biosciences-scopes.yml
- group: design
  href: https://artifacts.apis.io/droplet-biosciences/conventions/droplet-biosciences-conventions.yml
  title: ''
  type: Conventions
  url: conventions/droplet-biosciences-conventions.yml
- group: design
  href: https://artifacts.apis.io/droplet-biosciences/errors/droplet-biosciences-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/droplet-biosciences-problem-types.yml
- group: design
  href: https://artifacts.apis.io/droplet-biosciences/conformance/droplet-biosciences-conformance.yml
  title: ''
  type: Conformance
  url: conformance/droplet-biosciences-conformance.yml
- group: operate
  href: https://artifacts.apis.io/droplet-biosciences/rate-limits/droplet-biosciences-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/droplet-biosciences-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/droplet-biosciences/plans/droplet-biosciences-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/droplet-biosciences-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/droplet-biosciences/security/droplet-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/droplet-biosciences-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/droplet-biosciences/llms/droplet-biosciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/droplet-biosciences-llms.txt
- group: commercial
  href: https://artifacts.apis.io/droplet-biosciences/terms/droplet-biosciences-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/droplet-biosciences-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/droplet-biosciences/privacy/droplet-biosciences-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/droplet-biosciences-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/droplet-biosciences/eligibility/droplet-biosciences-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/droplet-biosciences-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/droplet-biosciences/ai-preferences/droplet-biosciences-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/droplet-biosciences-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/droplet-biosciences/data-license/droplet-biosciences-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/droplet-biosciences-data-license.yml
created: '2026-08-12'
description: 'Droplet Biosciences is a Cambridge, Massachusetts clinical-stage molecular diagnostics company, founded in 2021 by physician scientists and backed by The Engine Ventures, that has pioneered a lymph liquid biopsy platform for detecting molecular residual disease after cancer surgery. Rather than sampling blood, Droplet stabilizes and extracts lymphatic fluid from routine post-surgical drain material through a proprietary isolation process, yielding an analyte source in which circulating tumor DNA is present at substantially higher levels than in matched plasma. Its lead test, LymphDetect, is an ultra-sensitive tumor-informed ctDNA assay initially targeting HPV-independent head and neck squamous cell carcinoma, run out of the company''s own CLIA-licensed laboratory. Droplet is a laboratory and assay company, not a software vendor: it publishes no developer program, no documentation, no SDK and no OpenAPI. The machine-readable endpoints catalogued here are not a product API —
  they are the WordPress REST API, an OAuth 2.0 authorization server and three Model Context Protocol endpoints emitted by plugins on the company''s marketing site, all found live and callable on dropletbiosci.com during contract discovery on 2026-08-12.'
image: https://dropletbiosci.com/wp-content/uploads/2022/10/cropped-Droplet-Favicon-270x270.png
layout: provider
mcp_servers:
- description: Remote MCP server at dropletbiosci.com over streamable HTTP.
  name: Droplet Biosciences MCP Server
  slug: droplet-biosciences-mcp-yml
modified: '2026-08-12'
name: Droplet Biosciences
nav: Providers
network: true
overview: 'Droplet Biosciences is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Diagnostics, and Oncology.


  Droplet Biosciences'' developer surface includes authentication and 24 more developer resources.'
plans:
- name: Droplet Biosciences Plans Pricing
  plan_count: 0
  slug: droplet-biosciences-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Droplet Biosciences Rate Limits
  slug: droplet-biosciences-rate-limits
scopes:
- name: Droplet Biosciences Scopes
  scope_count: 1
  slug: droplet-biosciences-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 12.1
      score: 26.3
      weight: 0.15
    base: 19.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.29
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 70.0
    operational_transparency: 0.0
  previous_composite: 21.3
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/droplet-biosciences/droplet-biosciences-2026-09-02T145315.png
security:
- kind: authentication
  name: Droplet Biosciences Authentication
  slug: droplet-biosciences-authentication
  summary_line: none/oauth2/http · 3 schemes
- kind: domain-security
  name: Droplet Biosciences Domain Security
  slug: droplet-biosciences-domain-security
  summary_line: TLSv1.3 · DMARC
slug: droplet-biosciences
tags:
- Company
- Health
- Healthcare
- Diagnostics
- Oncology
- Genomics
- Liquid Biopsy
- Life Sciences
- Biotechnology
- Clinical Laboratory
website: https://dropletbiosci.com/
---
