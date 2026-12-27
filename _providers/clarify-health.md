---
access_model:
  confidence: medium
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/clarify-health/security/clarify-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clarify-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clarifyhealth.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clarifyhealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clarifyhealth.com/privacy-policy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://clarifyhealth.com/acceptable-use-policy
- group: other
  title: ''
  type: Resources
  url: https://clarifyhealth.com/resources
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clarify-health-solutions/
- group: company
  title: ''
  type: Blog
  url: https://clarifyhealth.com/resources
- group: company
  title: ''
  type: BlogRSS
  url: https://clarifyhealth.com/resource-source?format=rss
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clarifyhealth
- group: operate
  title: ''
  type: Contact
  url: https://clarifyhealth.com/contact-clarify
- group: company
  title: ''
  type: Careers
  url: https://clarifyhealth.com/careers
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clarifyhealth.com
- group: auth
  title: ''
  type: Compliance
  url: https://clarifyhealth.com/qe-public-reports
- group: agent
  href: https://artifacts.apis.io/clarify-health/well-known/clarify-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clarify-health-well-known.yml
- group: auth
  href: https://artifacts.apis.io/clarify-health/authentication/clarify-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clarify-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clarify-health/scopes/clarify-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clarify-health-scopes.yml
- group: design
  href: https://artifacts.apis.io/clarify-health/lifecycle/clarify-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clarify-health-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/clarify-health/mcp/clarify-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clarify-health-mcp.yml
- group: build
  href: https://artifacts.apis.io/clarify-health/packages/clarify-health-packages.yml
  title: ''
  type: Packages
  url: packages/clarify-health-packages.yml
- group: design
  href: https://artifacts.apis.io/clarify-health/conformance/clarify-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clarify-health-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clarify-health/llms/clarify-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clarify-health-llms.txt
- group: commercial
  href: https://artifacts.apis.io/clarify-health/plans/clarify-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clarify-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clarify-health/rate-limits/clarify-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clarify-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clarify-health/terms/clarify-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clarify-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clarify-health/privacy/clarify-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clarify-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clarify-health/eligibility/clarify-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clarify-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clarify-health/ai-preferences/clarify-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clarify-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clarify-health/data-license/clarify-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clarify-health-data-license.yml
coverage:
  checked: '2026-08-15'
  detail: Clarify Health's entire public surface is a 79-page Squarespace marketing site whose sitemap contains no developer, API or documentation path and whose pages contain zero occurrences of the word "API"; api., docs., developer., developers. and portal.clarifyhealth.com are all NXDOMAIN, and the only machine-readable documents the company serves anywhere are the OIDC discovery files on its Auth0 and Okta login hosts.
  evidence:
  - status: 200
    url: https://clarifyhealth.com/sitemap.xml
  - status: 404
    url: https://clarifyhealth.com/openapi.json
  - status: 404
    url: https://clarifyhealth.com/llms.txt
  - status: 404
    url: https://clarifyhealth.com/.well-known/agent-card.json
  - status: 200
    url: https://auth.clarifyhealth.com/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Clarify Health Solutions is a healthcare analytics and outcomes company that helps health systems, payers, and life sciences organizations understand cost, quality, and utilization across the care journey. Its flagship platform, Clarify Meridian, unifies referral intelligence, physician activation, consumer engagement, and outcomes attribution into a single analytics environment built on billions of longitudinal patient records and claims data. Clarify Health is backed by SoftBank Vision Fund and, in 2026, acquired Loyal Health to expand its consumer engagement capabilities. The company operates a SaaS analytics product rather than a public developer API; this profile tracks its identity and public web surface within the API Evangelist network.
image: https://clarifyhealth.com/favicon.ico
layout: provider
mcp_servers:
- description: MCP server; 5 tools listed.
  name: CMS Data.gov MCP Server
  slug: cms-data-gov-mcp-server
modified: '2026-08-15'
name: Clarify Health
nav: Providers
network: true
overview: 'Clarify Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Healthcare Analytics, Health Data, and Outcomes.


  Clarify Health''s developer surface includes engineering blog, authentication, and 27 more developer resources.'
plans:
- name: Clarify Health Plans Pricing
  plan_count: 0
  slug: clarify-health-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Clarify Health Rate Limits
  slug: clarify-health-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 12.1
      score: 28.1
      weight: 0.15
    base: 19.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.34
  coverage:
    artifact_dirs: 21
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.3
    operational_transparency: 19.0
  previous_composite: 22.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clarify-health/clarify-health-2026-07-25T205504.png
security:
- kind: authentication
  name: Clarify Health Authentication
  slug: clarify-health-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Clarify Health Domain Security
  slug: clarify-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clarify-health
tags:
- Company
- Health Tech
- Healthcare Analytics
- Health Data
- Outcomes
- Referral Intelligence
- Payers
- Life Sciences
website: https://clarifyhealth.com
---
