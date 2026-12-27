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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: UnGovr Agentic Access
  operation_count: 76
  slug: ungovr-org-agentic-access
  summary_line: 76 operations
api_count: 1
apis:
- baseURL: https://data.ungovr.org/v1
  baseurl_source: declared
  description: The Ai Laws API from UnGovr, for ai laws.
  name: UnGovr Ai Laws API
  slug: ungovr-org-ai-laws-api
- baseURL: https://data.ungovr.org/v1
  baseurl_source: declared
  description: The Cgj API from UnGovr, for cgj.
  name: UnGovr Cgj API
  slug: ungovr-org-cgj-api
- baseURL: https://data.ungovr.org/v1
  baseurl_source: declared
  description: The Crosswalk API from UnGovr, for crosswalk.
  name: UnGovr Crosswalk API
  slug: ungovr-org-crosswalk-api
- baseURL: https://data.ungovr.org/v1
  baseurl_source: declared
  description: The Entities API from UnGovr, for entities.
  name: UnGovr Entities API
  slug: ungovr-org-entities-api
- baseURL: https://data.ungovr.org/v1
  baseurl_source: declared
  description: The Laws API from UnGovr, for laws.
  name: UnGovr Laws API
  slug: ungovr-org-laws-api
- baseURL: https://data.ungovr.org/v1
  baseurl_source: declared
  description: The Meta API from UnGovr, for meta.
  name: UnGovr Meta API
  slug: ungovr-org-meta-api
- baseURL: https://data.ungovr.org/v1
  baseurl_source: declared
  description: The Names API from UnGovr, for names.
  name: UnGovr Names API
  slug: ungovr-org-names-api
- baseURL: https://data.ungovr.org/v1
  baseurl_source: declared
  description: The Products API from UnGovr, for products.
  name: UnGovr Products API
  slug: ungovr-org-products-api
- baseURL: https://data.ungovr.org/v1
  baseurl_source: declared
  description: The Products.json API from UnGovr, for products.json.
  name: UnGovr Products.json API
  slug: ungovr-org-products-json-api
- baseURL: https://data.ungovr.org/v1
  baseurl_source: declared
  description: The Request API from UnGovr, for request.
  name: UnGovr Request API
  slug: ungovr-org-request-api
- baseURL: https://data.ungovr.org/v1
  baseurl_source: declared
  description: The Schema API from UnGovr, for schema.
  name: UnGovr Schema API
  slug: ungovr-org-schema-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/ungovr-org/capabilities/ungovr-org-capability-edges.yml
  title: UnGovr Business Capability Map
  type: CapabilityMap
  url: capabilities/ungovr-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ungovr-org/agentic-access/ungovr-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ungovr-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ungovr-org/rules/ungovr-org-rules.yml
  title: ''
  type: Spectral
  url: rules/ungovr-org-rules.yml
- group: auth
  href: https://artifacts.apis.io/ungovr-org/security/ungovr-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ungovr-org-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ungovr-org/errors/ungovr-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ungovr-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ungovr-org/conformance/ungovr-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ungovr-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ungovr-org/llms/ungovr-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ungovr-org-llms.txt
- group: auth
  href: https://artifacts.apis.io/ungovr-org/well-known/ungovr-org-ungovr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ungovr-org-ungovr-security.txt
- group: auth
  href: https://artifacts.apis.io/ungovr-org/well-known/ungovr-org-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ungovr-org-status-security.txt
- group: auth
  href: https://artifacts.apis.io/ungovr-org/well-known/ungovr-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ungovr-org-security.txt
- group: auth
  href: https://artifacts.apis.io/ungovr-org/well-known/ungovr-org-law-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ungovr-org-law-security.txt
- group: auth
  href: https://artifacts.apis.io/ungovr-org/well-known/ungovr-org-labs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ungovr-org-labs-security.txt
- group: auth
  href: https://artifacts.apis.io/ungovr-org/well-known/ungovr-org-data-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ungovr-org-data-security.txt
- group: agent
  href: https://artifacts.apis.io/ungovr-org/well-known/ungovr-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ungovr-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/ungovr-org/hosts/ungovr-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ungovr-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/ungovr-org/vendors/ungovr-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ungovr-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ungovr.org/terms
- group: operate
  title: ''
  type: Support
  url: https://ungovr.org/support/new?src=www
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ungovr.org/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.ungovr.org/media
- group: start
  title: ''
  type: Login
  url: https://ungovr.org/login
- group: docs
  title: ''
  type: APIReference
  url: https://www.ungovr.org/open-data/api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ungovr
- group: auth
  href: https://artifacts.apis.io/ungovr-org/authentication/ungovr-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ungovr-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ungovr-org/security/ungovr-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ungovr-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ungovr-org/security/ungovr-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ungovr-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ungovr.org/
created: '2026-11-27'
description: UnGovr is a nonprofit organization that maps government entities worldwide and builds open tools that run on this data. It aims to accelerate transparency and trust in government by providing a public‑interest identity, geography, and routing layer. The platform offers an Atlas of entities, request and monitoring tools, and open data APIs for developers, journalists, researchers, and civic tech.
image: https://www.ungovr.org/static/images/social-share.png
layout: provider
modified: '2026-11-27'
name: UnGovr
nav: Providers
network: true
overview: 'UnGovr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Ai Laws API, Cgj API, Crosswalk API, and 8 more. Tagged areas include Company, Non-Profit, Civic Tech, Open Data, and Transparency.


  The UnGovr catalog on APIs.io includes 1 Spectral governance ruleset.


  UnGovr''s developer surface includes support, API reference, authentication, and 24 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: UnGovr API Rules
  rule_count: 36
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 4
  slug: ungovr-org-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 13.3
      score: 30.9
      weight: 0.15
    base: 35.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.13
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 23.3
    discoverability: 85.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: UnGovr Authentication
  slug: ungovr-org-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: UnGovr Domain Security
  slug: ungovr-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UnGovr Vulnerability Disclosure
  slug: ungovr-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ungovr-org
tags:
- Company
- Non-Profit
- Civic Tech
- Open Data
- Transparency
website: https://ungovr.org/
---
