---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/aerwave/security/aerwave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aerwave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aerwave.com/
- group: company
  title: ''
  type: Blog
  url: https://www.aerwave.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.aerwave.com/blog-feed.xml
- group: operate
  title: ''
  type: Support
  url: https://www.aerwave.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://aerwave.zendesk.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://register.getaerwave.com
- group: start
  title: ''
  type: Login
  url: https://portal.getaerwave.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aerwave.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aerwave.com/privacy-policy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://www.aerwave.com/acceptable-use-policy
- group: company
  title: ''
  type: Press
  url: https://www.aerwave.com/press
- group: operate
  title: ''
  type: Contact
  url: https://www.aerwave.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aerwave
- group: company
  title: ''
  type: Careers
  url: https://www.aerwave.com/careers
- group: agent
  href: https://artifacts.apis.io/aerwave/llms/aerwave-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aerwave-llms.txt
- group: agent
  href: https://artifacts.apis.io/aerwave/mcp/aerwave-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aerwave-mcp.yml
- group: design
  href: https://artifacts.apis.io/aerwave/conformance/aerwave-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aerwave-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/aerwave/plans/aerwave-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aerwave-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aerwave/rate-limits/aerwave-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aerwave-rate-limits.yml
- group: other
  title: ''
  type: NetworkManagementPolicy
  url: https://www.aerwave.com/accessibility-statement-1
- group: other
  title: ''
  type: Accessibility
  url: https://www.aerwave.com/accessibility-statement
- group: commercial
  href: https://artifacts.apis.io/aerwave/terms/aerwave-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aerwave-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aerwave/privacy/aerwave-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aerwave-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aerwave/eligibility/aerwave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aerwave-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aerwave/data-license/aerwave-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aerwave-data-license.yml
coverage:
  checked: '2026-09-12'
  detail: 'Aerwave sells managed Wi-Fi as an operated service, not as a developer product: aerwave.com is a Wix marketing site with no developer, API or documentation link anywhere in its navigation or sitemap, the only two application hosts are Blazor WebAssembly apps for resident registration and the resident portal, and api/docs/developer/portal subdomains on aerwave.com all return NXDOMAIN.'
  evidence:
  - status: 400
    url: https://www.aerwave.com/openapi.json
  - status: 404
    url: https://portal.getaerwave.com/openapi.json
  - status: 400
    url: https://www.aerwave.com/.well-known/api-catalog
  - status: 200
    url: https://www.aerwave.com/pages-sitemap.xml
  - status: 200
    url: https://www.aerwave.com/llms.txt
  - status: 200
    url: https://www.aerwave.com/_api/mcp
  reason: no-developer-program
  state: none
created: '2026-09-12'
description: Aerwave is a Dallas, Texas managed Wi-Fi provider founded in 2019 that builds and operates fiber-backed, property-wide wireless networks for multifamily apartment communities and student housing. Its HomeWiFi platform gives each resident a private, VLAN-isolated network with individual encryption and instant-on gigabit service without a rented router, while property owners and managers get a SaaS portal for network management, resident onboarding and support. Aerwave publishes no public developer program or API documentation; the machine-readable surface it does serve is an llms.txt and a live, anonymous Model Context Protocol endpoint on its marketing site, both provided by its Wix hosting platform.
image: https://register.getaerwave.com/images/aerwave_website_logo.png
layout: provider
mcp_servers:
- description: 'Aerwave serves a live, anonymous Model Context Protocol endpoint at https://www.aerwave.com/_api/mcp. It is advertised in the company''s own llms.txt at https://www.aerwave.com/llms.txt and answered a '
  name: Aerwave Site MCP
  slug: aerwave-site-mcp
modified: '2026-09-12'
name: Aerwave
nav: Providers
network: true
overview: 'Aerwave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Managed WiFi, Multifamily, Real Estate, and Telecommunications.


  Aerwave''s developer surface includes engineering blog, support, signup flow, and 23 more developer resources.'
plans:
- name: Aerwave Plans Pricing
  plan_count: 0
  slug: aerwave-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Aerwave Rate Limits
  slug: aerwave-rate-limits
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 20.4
      score: 13.2
      weight: 0.15
    base: 17.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.58
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.0
    operational_transparency: 0.0
  previous_composite: 16.6
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 13.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aerwave/aerwave-2026-10-11T092955.png
security:
- kind: domain-security
  name: Aerwave Domain Security
  slug: aerwave-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: aerwave
tags:
- Company
- Managed WiFi
- Multifamily
- Real Estate
- Telecommunications
- Internet Service Provider
- Connectivity
- Smart Buildings
- PropTech
website: https://www.aerwave.com/
---
