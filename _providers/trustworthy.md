---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: build
  href: https://artifacts.apis.io/trustworthy/integrations/trustworthy-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trustworthy-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/trustworthy/plans/trustworthy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trustworthy-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/trustworthy/llms/trustworthy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustworthy-llms.txt
- group: other
  href: https://artifacts.apis.io/trustworthy/hosts/trustworthy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trustworthy-hosts.yml
- group: other
  href: https://artifacts.apis.io/trustworthy/vendors/trustworthy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trustworthy-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.trustworthy.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://help.trustworthy.com/en/categories/2150849-getting-started
- group: auth
  href: https://artifacts.apis.io/trustworthy/security/trustworthy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustworthy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trustworthy.com/
- group: company
  title: ''
  type: Blog
  url: https://www.trustworthy.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trustworthy.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.trustworthy.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trustworthy.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trustworthy.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.trustworthy.com/security
- group: company
  title: ''
  type: About
  url: https://www.trustworthy.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trustworthyco/
- group: other
  title: ''
  type: X-SecondaryMarketListing
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-24'
  detail: Trustworthy's site (www.trustworthy.com, sitemap) and Intercom help center (help.trustworthy.com) document a consumer/advisor Family Operating System app with no API, developer or webhook pages; preflight probes of api.trustworthy.com, www, help and secure for OpenAPI/AsyncAPI/GraphQL/MCP found nothing, and the only integration page is a ScanSnap scanner integration.
  evidence:
  - status: 200
    url: https://www.trustworthy.com/
  - status: 200
    url: https://help.trustworthy.com/
  - status: 200
    url: https://www.trustworthy.com/scansnap-integration
  - status: 200
    url: https://www.trustworthy.com/advisors
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Trustworthy (Trustworthy Company, San Francisco) builds the Family Operating System, a secure digital storage and organization platform that keeps a family's vital information -- estate planning documents, medical records, insurance, IDs, passwords and household details -- secure, private and accessible, with sharing for family members and a portal for financial advisors and partners. The company was surfaced via the API Evangelist harvest backlog from a secondary-market listing (Nasdaq Private Market); no public developer API is advertised on its site.
image: https://framerusercontent.com/images/QJXvgJC1qq7Syu3vUTjzyYTbRo.png
layout: provider
modified: '2026-12-24'
name: Trustworthy
nav: Providers
network: true
overview: 'Trustworthy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Family Office, Digital Vault, Estate Planning, and Document Management.


  Trustworthy''s developer surface includes getting-started guide, engineering blog, pricing, support, and 14 more developer resources.'
plans:
- name: Trustworthy Plans Pricing
  plan_count: 4
  slug: trustworthy-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 20.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trustworthy Domain Security
  slug: trustworthy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: trustworthy
tags:
- Company
- Family Office
- Digital Vault
- Estate Planning
- Document Management
- Personal Finance
- Security
website: https://www.trustworthy.com/
---
