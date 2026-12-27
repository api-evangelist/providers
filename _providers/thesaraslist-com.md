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
    consent_identity: signal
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://thesaraslist.com/
  baseurl_source: declared
  description: The CompanyEndpoints API from Sara's List — 3 operation(s) for companyendpoints.
  name: Sara's List Company Endpoints API
  slug: thesaraslist-com-companyendpoints-api
- baseURL: https://thesaraslist.com/
  baseurl_source: declared
  description: The JobEndpoints API from Sara's List — 2 operation(s) for jobendpoints.
  name: Sara's List Job Endpoints API
  slug: thesaraslist-com-jobendpoints-api
- baseURL: https://thesaraslist.com/
  baseurl_source: declared
  description: The MetaEndpoints API from Sara's List — 2 operation(s) for metaendpoints.
  name: Sara's List Meta Endpoints API
  slug: thesaraslist-com-metaendpoints-api
- baseURL: https://thesaraslist.com/
  baseurl_source: declared
  description: The SarasList.Web API from Sara's List — 11 operation(s) for saraslist.web.
  name: Sara's List Saras List.Web API
  slug: thesaraslist-com-saraslist-web-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/thesaraslist-com/llms/thesaraslist-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thesaraslist-com-llms.txt
- group: other
  href: https://artifacts.apis.io/thesaraslist-com/hosts/thesaraslist-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thesaraslist-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thesaraslist-com/vendors/thesaraslist-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thesaraslist-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://thesaraslist.com/tags/security
- group: commercial
  title: ''
  type: Pricing
  url: https://thesaraslist.com/jobs/pricing-operations-lead-decagon-san-francisco-ca-464ebf00
- group: start
  title: ''
  type: Login
  url: https://thesaraslist.com/login
- group: other
  title: ''
  type: Leadership
  url: https://thesaraslist.com/tags/leadership
- group: auth
  href: https://artifacts.apis.io/thesaraslist-com/security/thesaraslist-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thesaraslist-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thesaraslist.com/
- group: company
  title: ''
  type: Blog
  url: https://thesaraslist.com/blog
- group: other
  title: ''
  type: Developers
  url: https://thesaraslist.com/developers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thesaraslist.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thesaraslist.com/privacy
created: '2026-11-26'
description: Sara's List is a job board platform that connects early‑stage startup talent with equity‑sharing opportunities. It curates roles at growth‑stage companies, allowing employees to build real wealth through stock options. The site offers remote, on‑site and hybrid listings across industries, and provides filters for location, experience level, and compensation. Sara's List also features company spotlights, a weekly newsletter, and resources for job seekers to stay informed about emerging opportunities.
image: https://thesaraslist.com/assets/og-images/home/index.webp
layout: provider
modified: '2026-11-26'
name: Sara's List
nav: Providers
network: true
overview: 'Sara''s List publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Company Endpoints API, Job Endpoints API, Meta Endpoints API, and 1 more. Tagged areas include Job Board, Startup Jobs, Equity Compensation, and Remote Jobs.


  The Sara''s List catalog on APIs.io includes 1 Spectral governance ruleset.


  Sara''s List''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Sara's List API Rules
  rule_count: 27
  severity_counts:
    error: 24
    hint: 0
    info: 2
    warn: 1
  slug: thesaraslist-com-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.29
  coverage:
    artifact_dirs: 16
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 43.7
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 28.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Sara's List Domain Security
  slug: thesaraslist-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thesaraslist-com
tags:
- Job Board
- Startup Jobs
- Equity Compensation
- Remote Jobs
website: https://thesaraslist.com/
---
