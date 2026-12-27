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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/withflint-com/llms/withflint-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withflint-com-llms.txt
- group: other
  href: https://artifacts.apis.io/withflint-com/hosts/withflint-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/withflint-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/withflint-com/vendors/withflint-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/withflint-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/withflint-com/security/withflint-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withflint-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withflint.com
- group: company
  title: ''
  type: Blog
  url: https://withflint.com/blog
- group: company
  title: ''
  type: About
  url: https://withflint.com/about
- group: start
  title: ''
  type: Login
  url: https://portal.withflint.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withflint.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withflint.com/terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withflint
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/withflint/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://withflint.com/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Flint is a healthcare recruiting and green-card-sponsorship staffing service; withflint.com, its llms.txt and its sitemap list only candidate, facility-partner, about, blog and legal pages, portal.withflint.com is a candidate sign-in page, and api.withflint.com does not resolve, so there is no API, SDK or developer documentation to profile.
  evidence:
  - status: 200
    url: https://withflint.com/
  - status: 200
    url: https://withflint.com/llms.txt
  - status: 200
    url: https://portal.withflint.com/
  - status: 200
    url: https://withflint.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: 'Flint is a U.S. healthcare recruiting company, founded in 2024, that connects nurses, CNAs and other healthcare workers already in the United States with hospitals and nursing homes that sponsor a green card from day one, covering immigration filing, lawyer, licensing and relocation costs. Facilities pay Flint to hire vetted, sponsored long-term staff instead of agency labor. Flint is an employment service, not a software vendor: it runs a candidate portal and application site for its own recruiting, and publishes no public API, SDK, webhooks or developer documentation.'
image: https://cdn.prod.website-files.com/6ab9ba4aeffb3329202448ee/6ad65be7191f5571dbdd1a25_og-home.jpg
layout: provider
modified: '2026-12-24'
name: Flint
nav: Providers
network: true
overview: 'Flint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Healthcare, Staffing, and Immigration.


  Flint''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 12.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.95
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flint Domain Security
  slug: withflint-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: withflint-com
tags:
- Company
- Recruiting
- Healthcare
- Staffing
- Immigration
- Nursing
website: https://withflint.com
---
