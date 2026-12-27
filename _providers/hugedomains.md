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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: HugeDomains Agentic Access
  operation_count: 2
  slug: hugedomains-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://api.hugedomains.com
  baseurl_source: declared
  description: The Public Catalog API from HugeDomains — 2 operation(s) for public catalog.
  name: HugeDomains Public Catalog API
  slug: hugedomains-public-catalog-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/hugedomains/data-model/hugedomains-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hugedomains-data-model.yml
- group: agent
  href: https://artifacts.apis.io/hugedomains/agentic-access/hugedomains-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hugedomains-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/hugedomains/rules/hugedomains-rules.yml
  title: ''
  type: Spectral
  url: rules/hugedomains-rules.yml
- group: design
  href: https://artifacts.apis.io/hugedomains/vocabulary/hugedomains-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hugedomains-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hugedomains/errors/hugedomains-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hugedomains-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hugedomains/conformance/hugedomains-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hugedomains-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hugedomains/llms/hugedomains-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hugedomains-llms.txt
- group: agent
  href: https://artifacts.apis.io/hugedomains/well-known/hugedomains-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hugedomains-well-known.yml
- group: other
  href: https://artifacts.apis.io/hugedomains/hosts/hugedomains-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hugedomains-hosts.yml
- group: other
  href: https://artifacts.apis.io/hugedomains/vendors/hugedomains-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hugedomains-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hugeDomains.com/terms.cfm
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hugeDomains.com/privacy_policy.cfm
- group: docs
  title: ''
  type: APIReference
  url: https://api.hugedomains.com/documentation/index.html
- group: auth
  href: https://artifacts.apis.io/hugedomains/security/hugedomains-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hugedomains-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hugedomains.com/
created: '2026-12-03'
description: HugeDomains, founded in 2005, is a leading domain name marketplace offering millions of domain names for sale. The company provides a searchable catalog, financing options, and a 30‑day money‑back guarantee, helping individuals and businesses find the perfect domain. With a focus on customer service, HugeDomains assists customers through a dedicated support team and secure shopping experience.
image: https://static.hugedomains.com/images/hdv3-img/og_hugedomains.png
json_schemas:
- name: PublicApiInfo
  property_count: 0
  slug: hugedomains-public-api-info
- name: PublicDomain
  property_count: 0
  slug: hugedomains-public-domain
layout: provider
modified: '2026-12-03'
name: HugeDomains
nav: Providers
network: true
overview: 'HugeDomains publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Public Catalog API. Tagged areas include Domain, Marketplace, E-Commerce, DNS, and Branding.


  The HugeDomains catalog on APIs.io includes 1 Spectral governance ruleset.


  HugeDomains'' developer surface includes API reference and 14 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: HugeDomains API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: hugedomains-rules
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 29.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.74
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 54.0
    developer_ergonomics: 7.0
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hugedomains/hugedomains-2026-12-08T215338.png
security:
- kind: domain-security
  name: HugeDomains Domain Security
  slug: hugedomains-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hugedomains
tags:
- Domain
- Marketplace
- E-Commerce
- DNS
- Branding
website: https://www.hugedomains.com/
---
