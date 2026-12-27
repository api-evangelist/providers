---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: DNSimple Agentic Access
  operation_count: 18
  slug: dnsimple-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 7
apis:
- baseURL: https://api.dnsimple.com/v2
  baseurl_source: spec
  description: The Accounts API from DNSimple — 1 operation(s) for accounts.
  name: DNSimple Accounts API
  slug: dnsimple-accounts-api
- baseURL: https://api.dnsimple.com/v2
  baseurl_source: spec
  description: The Certificates API from DNSimple — 1 operation(s) for certificates.
  name: DNSimple Certificates API
  slug: dnsimple-certificates-api
- baseURL: https://api.dnsimple.com/v2
  baseurl_source: spec
  description: The Contacts API from DNSimple — 1 operation(s) for contacts.
  name: DNSimple Contacts API
  slug: dnsimple-contacts-api
- baseURL: https://api.dnsimple.com/v2
  baseurl_source: spec
  description: The Domains API from DNSimple — 2 operation(s) for domains.
  name: DNSimple Domains API
  slug: dnsimple-domains-api
- baseURL: https://api.dnsimple.com/v2
  baseurl_source: spec
  description: The Webhooks API from DNSimple — 1 operation(s) for webhooks.
  name: DNSimple Webhooks API
  slug: dnsimple-webhooks-api
- baseURL: https://api.dnsimple.com/v2
  baseurl_source: spec
  description: The Whoami API from DNSimple — 1 operation(s) for whoami.
  name: DNSimple Whoami API
  slug: dnsimple-whoami-api
- baseURL: https://api.dnsimple.com/v2
  baseurl_source: spec
  description: The Zones API from DNSimple — 4 operation(s) for zones.
  name: DNSimple Zones API
  slug: dnsimple-zones-api
artifact_total: 23
collections:
- collection_type: open
  name: DNSimple Accounts API
  slug: open-dnsimple-accounts-api
- collection_type: open
  name: DNSimple Accounts Certificates API
  slug: open-dnsimple-certificates-api
- collection_type: open
  name: DNSimple Accounts Contacts API
  slug: open-dnsimple-contacts-api
- collection_type: open
  name: DNSimple Accounts Domains API
  slug: open-dnsimple-domains-api
- collection_type: open
  name: DNSimple Accounts Webhooks API
  slug: open-dnsimple-webhooks-api
- collection_type: open
  name: DNSimple Accounts Whoami API
  slug: open-dnsimple-whoami-api
- collection_type: open
  name: DNSimple Accounts Zones API
  slug: open-dnsimple-zones-api
- collection_type: open
  name: DNSimple API
  slug: open-dnsimple
common:
- group: operate
  href: https://artifacts.apis.io/dnsimple/rate-limits/dnsimple-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dnsimple-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dnsimple/finops/dnsimple-finops.yml
  title: ''
  type: FinOps
  url: finops/dnsimple-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://dnsimple.com/pricing
- group: commercial
  href: https://artifacts.apis.io/dnsimple/plans/dnsimple-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dnsimple-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.dnsimple.com/
- group: other
  href: https://artifacts.apis.io/dnsimple/capabilities/dnsimple-capability-edges.yml
  title: DNSimple Business Capability Map
  type: CapabilityMap
  url: capabilities/dnsimple-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dnsimple/agentic-access/dnsimple-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dnsimple-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dnsimple/security/dnsimple-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dnsimple-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dnsimple/authentication/dnsimple-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dnsimple-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dnsimple
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dnsimple
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.dnsimple.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://blog.dnsimple.com/feed.xml
created: '2025-02-09'
description: DNSimple is a domain management and DNS hosting service that provides users with a simple and easy way to manage their domain names and DNS settings. With DNSimple, users can register new domain names, transfer existing ones, and easily update DNS records to point their domains to the desired servers. The service also offers features like automatic SSL certificate provisioning, domain forwarding, and email forwarding to help users optimize their online presence.
finops:
- has_sources: false
  method: generated
  name: DNSimple Finops
  primary_unit: request
  service_category: API
  slug: dnsimple-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dnsimple.png
layout: provider
modified: '2026-05-19'
name: DNSimple
nav: Providers
network: true
overview: 'DNSimple is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Accounts API, Certificates API, Contacts API, and 4 more. Tagged areas include DNS and Domains.


  The DNSimple catalog on APIs.io includes 1 Spectral governance ruleset.


  DNSimple''s developer surface includes pricing, authentication, engineering blog, and 10 more developer resources.'
plans:
- name: DNSimple Plans Pricing
  plan_count: 3
  slug: dnsimple-plans-pricing
- name: DNSimple Price Estimates
  plan_count: 0
  slug: dnsimple-price-estimates
random_paper: 20
rate_limits:
- limit_count: 5
  name: DNSimple Rate Limits
  slug: dnsimple-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: DNSimple API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: dnsimple-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.38
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.5
    catalog_earned_first_party: 12.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 14.0
    discoverability: 60.7
    operational_transparency: 11.9
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dnsimple/dnsimple-2026-06-20T180100.png
security:
- kind: authentication
  name: DNSimple Authentication
  slug: dnsimple-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DNSimple Domain Security
  slug: dnsimple-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dnsimple
tags:
- DNS
- Domains
website: https://www.dnsimple.com/
---
