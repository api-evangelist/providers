---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Anonymous Model Context Protocol endpoint served from the Doctor Anywhere Thailand site (Wix Site MCP). Advertised in the site llms.txt; an unauthenticated tools/list returns nine tools covering busin
  name: Doctor Anywhere Thailand Site MCP
  slug: site-mcp-th
- description: Anonymous Model Context Protocol endpoint served from the Doctor Anywhere Malaysia site (Wix Site MCP). Advertised in the site llms.txt; an unauthenticated tools/list returns the same nine-tool surfac
  name: Doctor Anywhere Malaysia Site MCP
  slug: site-mcp-my
- description: 'Anonymous Model Context Protocol endpoint served from the Doctor Anywhere Indonesia site (Wix Site MCP). Advertised in the Indonesian-language site llms.txt; an unauthenticated tools/list returns the '
  name: Doctor Anywhere Indonesia Site MCP
  slug: site-mcp-id
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/doctor-anywhere/security/doctor-anywhere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doctor-anywhere-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doctoranywhere.com/
- group: company
  title: ''
  type: About
  url: https://doctoranywhere.com/about/
- group: company
  title: ''
  type: Blog
  url: https://doctoranywhere.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://support.doctoranywhere.com/
- group: operate
  title: ''
  type: ContactForm
  url: https://support.doctoranywhere.com/hc/en-sg/requests/new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doctoranywhere.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doctoranywhere.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/doctor-anywhere
- group: start
  title: ''
  type: SignUp
  url: https://doctoranywhere.sng.link/Avkkq/kxbn/fkdv
- group: company
  title: ''
  type: Careers
  url: https://doctoranywhere.com/careers/
- group: commercial
  title: ''
  type: Pricing
  url: https://doctoranywhere.com/da-virtual-clinic/
- group: agent
  href: https://artifacts.apis.io/doctor-anywhere/mcp/doctor-anywhere-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/doctor-anywhere-mcp.yml
- group: agent
  href: https://artifacts.apis.io/doctor-anywhere/llms/doctor-anywhere-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doctor-anywhere-llms.txt
- group: agent
  href: https://artifacts.apis.io/doctor-anywhere/well-known/doctor-anywhere-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doctor-anywhere-well-known.yml
- group: auth
  href: https://artifacts.apis.io/doctor-anywhere/authentication/doctor-anywhere-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doctor-anywhere-authentication.yml
- group: design
  href: https://artifacts.apis.io/doctor-anywhere/conventions/doctor-anywhere-conventions.yml
  title: ''
  type: Conventions
  url: conventions/doctor-anywhere-conventions.yml
- group: design
  href: https://artifacts.apis.io/doctor-anywhere/conformance/doctor-anywhere-conformance.yml
  title: ''
  type: Conformance
  url: conformance/doctor-anywhere-conformance.yml
- group: design
  href: https://artifacts.apis.io/doctor-anywhere/lifecycle/doctor-anywhere-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/doctor-anywhere-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/doctor-anywhere/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/doctor-anywhere/terms/doctor-anywhere-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doctor-anywhere-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doctor-anywhere/privacy/doctor-anywhere-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doctor-anywhere-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doctor-anywhere/eligibility/doctor-anywhere-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doctor-anywhere-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/doctor-anywhere/ai-preferences/doctor-anywhere-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/doctor-anywhere-ai-preferences.yml
created: '2026-08-04'
description: Doctor Anywhere is a Singapore-headquartered, tech-led regional healthcare company founded in 2015 that delivers telehealth and in-person care to more than 2.8 million users across Southeast Asia — Singapore, Malaysia, Thailand, the Philippines and Indonesia. Its consumer app and web properties cover 24-hour virtual GP clinics, specialist and mental-wellness teleconsults, doctor house calls, DA Clinics, health screenings, vaccinations, childhood immunisation, chronic-disease and weight-management programmes, medication delivery, the DA Marketplace health-products storefront, DA MedSuites screening and imaging, and corporate wellness and pre-employment screening for employers. Doctor Anywhere does not operate a public developer portal or publish an OpenAPI definition; its platform APIs run behind an Apigee gateway serving its own apps, while its regional marketing sites (Malaysia, Thailand, Indonesia) publish an llms.txt and expose an anonymous Model Context Protocol endpoint
  for agent access to public site content.
image: https://doctoranywhere.com/wp-content/uploads/2025/06/cropped-DA-Tab-logo-02.png
layout: provider
mcp_servers:
- description: Remote MCP server at doctoranywhere.co.th; 10 tools listed.
  name: Doctor Anywhere MCP Server
  slug: doctor-anywhere-mcp-yml
modified: '2026-08-04'
name: Doctor Anywhere
nav: Providers
network: true
overview: 'Doctor Anywhere is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Digital Health, and Health Screening.


  Doctor Anywhere''s developer surface includes engineering blog, support, signup flow, pricing, authentication, and 19 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    base: 23.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.72
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 20.3
    discoverability: 80.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 23.7
  provenance:
    conformance: derived
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/doctor-anywhere/doctor-anywhere-2026-08-07T164459.png
security:
- kind: authentication
  name: Doctor Anywhere Authentication
  slug: doctor-anywhere-authentication
  summary_line: none/session-token · 2 schemes
- kind: domain-security
  name: Doctor Anywhere Domain Security
  slug: doctor-anywhere-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Look up Doctor Anywhere regional services over MCP
  slug: doctor-anywhere-site-mcp-lookup
  url: https://artifacts.apis.io/doctor-anywhere/skills/doctor-anywhere-site-mcp-lookup.md
slug: doctor-anywhere
tags:
- Company
- Healthcare
- Telehealth
- Digital Health
- Health Screening
- Corporate Wellness
- Singapore
- Southeast Asia
- MCP
website: https://doctoranywhere.com/
---
