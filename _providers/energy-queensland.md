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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Energy Queensland Agentic Access
  operation_count: 27
  slug: energy-queensland-agentic-access
  summary_line: 27 operations
api_count: 2
apis:
- baseURL: https://cdr.energymadeeasy.gov.au/ergon/cds-au/v1
  baseurl_source: declared
  description: Data Holder Customer endpoints
  name: Energy Queensland Data Holder Customers API
  slug: energy-queensland-data-holder-customers-api
- baseURL: https://cdr.energymadeeasy.gov.au/ergon/cds-au/v1
  baseurl_source: declared
  description: Data Holder Operations endpoints
  name: Energy Queensland Data Holder Operations API
  slug: energy-queensland-data-holder-operations-api
- baseURL: https://cdr.energymadeeasy.gov.au/ergon/cds-au/v1
  baseurl_source: declared
  description: Distributed Energy Resource endpoints
  name: Energy Queensland Distributed Energy Resources API
  slug: energy-queensland-distributed-energy-resources-api
- baseURL: https://cdr.energymadeeasy.gov.au/ergon/cds-au/v1
  baseurl_source: declared
  description: Electricity Service Point endpoints
  name: Energy Queensland Electricity Service Points API
  slug: energy-queensland-electricity-service-points-api
- baseURL: https://cdr.energymadeeasy.gov.au/ergon/cds-au/v1
  baseurl_source: declared
  description: Electricity Usage endpoints
  name: Energy Queensland Electricity Usage API
  slug: energy-queensland-electricity-usage-api
- baseURL: https://cdr.energymadeeasy.gov.au/ergon/cds-au/v1
  baseurl_source: declared
  description: Energy Account Balance endpoints
  name: Energy Queensland Energy Account Balances API
  slug: energy-queensland-energy-account-balances-api
- baseURL: https://cdr.energymadeeasy.gov.au/ergon/cds-au/v1
  baseurl_source: declared
  description: Energy Account Billing endpoints
  name: Energy Queensland Energy Account Billing API
  slug: energy-queensland-energy-account-billing-api
- baseURL: https://cdr.energymadeeasy.gov.au/ergon/cds-au/v1
  baseurl_source: declared
  description: Energy Account endpoints
  name: Energy Queensland Energy Accounts API
  slug: energy-queensland-energy-accounts-api
- baseURL: https://cdr.energymadeeasy.gov.au/ergon/cds-au/v1
  baseurl_source: declared
  description: Energy Plan endpoints
  name: Energy Queensland Energy Plans API
  slug: energy-queensland-energy-plans-api
artifact_total: 20
collections:
- collection_type: open
  name: CDR Common API
  slug: open-energy-queensland-cds-common
- collection_type: open
  name: CDR Energy API
  slug: open-energy-queensland-cds-energy
common:
- group: agent
  href: https://artifacts.apis.io/energy-queensland/skills/energy-queensland-read-ergon-tariff-plans.md
  title: ''
  type: AgentSkill
  url: skills/energy-queensland-read-ergon-tariff-plans.md
- group: agent
  href: https://artifacts.apis.io/energy-queensland/skills/energy-queensland-check-cdr-availability.md
  title: ''
  type: AgentSkill
  url: skills/energy-queensland-check-cdr-availability.md
- group: agent
  href: https://artifacts.apis.io/energy-queensland/skills/energy-queensland-consume-accredited-energy-data.md
  title: ''
  type: AgentSkill
  url: skills/energy-queensland-consume-accredited-energy-data.md
- group: agent
  href: https://artifacts.apis.io/energy-queensland/mcp/energy-queensland-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/energy-queensland-mcp.yml
- group: agent
  href: https://artifacts.apis.io/energy-queensland/agentic-access/energy-queensland-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/energy-queensland-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/energy-queensland/security/energy-queensland-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/energy-queensland-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/energy-queensland/authentication/energy-queensland-authentication.yml
  title: ''
  type: Authentication
  url: authentication/energy-queensland-authentication.yml
- group: auth
  href: https://artifacts.apis.io/energy-queensland/scopes/energy-queensland-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/energy-queensland-scopes.yml
- group: design
  href: https://artifacts.apis.io/energy-queensland/conventions/energy-queensland-conventions.yml
  title: ''
  type: Conventions
  url: conventions/energy-queensland-conventions.yml
- group: design
  href: https://artifacts.apis.io/energy-queensland/errors/energy-queensland-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/energy-queensland-problem-types.yml
- group: design
  href: https://artifacts.apis.io/energy-queensland/lifecycle/energy-queensland-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/energy-queensland-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://public.cdr.ergonretail.com.au/cds-au/v1/discovery/status
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/includes/endpoint-version-schedule/
- group: operate
  href: https://artifacts.apis.io/energy-queensland/changelog/energy-queensland-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/energy-queensland-changelog.yml
- group: operate
  href: https://artifacts.apis.io/energy-queensland/rate-limits/energy-queensland-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/energy-queensland-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/energy-queensland/conformance/energy-queensland-conformance.yml
  title: ''
  type: Conformance
  url: conformance/energy-queensland-conformance.yml
- group: auth
  href: https://artifacts.apis.io/energy-queensland/conformance/energy-queensland-conformance.yml
  title: ''
  type: Compliance
  url: conformance/energy-queensland-conformance.yml
- group: design
  href: https://artifacts.apis.io/energy-queensland/data-model/energy-queensland-data-model.yml
  title: ''
  type: DataModel
  url: data-model/energy-queensland-data-model.yml
- group: build
  href: https://artifacts.apis.io/energy-queensland/packages/energy-queensland-packages.yml
  title: ''
  type: Packages
  url: packages/energy-queensland-packages.yml
- group: agent
  href: https://artifacts.apis.io/energy-queensland/llms/energy-queensland-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/energy-queensland-llms.txt
- group: agent
  href: https://artifacts.apis.io/energy-queensland/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/energy-queensland/overlays/energy-queensland-cds-energy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/energy-queensland-cds-energy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/energy-queensland/overlays/energy-queensland-cds-common-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/energy-queensland-cds-common-overlay.yaml
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#energy-apis
- group: company
  title: ''
  type: Website
  url: https://www.energyq.com.au/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Energy-Queensland
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/energyq
- group: operate
  title: ''
  type: Status
  url: https://public.cdr.ergonretail.com.au/cds-au/v1/discovery/status
- group: start
  title: ''
  type: Registry
  url: https://api.cdr.gov.au/cdr-register/v1/energy/data-holders/brands/summary
- group: docs
  title: ''
  type: Documentation
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: other
  title: ''
  type: Data
  url: https://www.data.qld.gov.au/dataset/ergon-energy-electrical-distribution-network-series
- group: other
  title: ''
  type: Regulatory
  url: https://www.accc.gov.au/public-registers/exemption-for-ergon-energy-queensland-pty-ltd
created: '2026-07-27'
description: 'Energy Queensland Limited is the Queensland Government-owned corporation formed on 30 June 2016 by merging Ergon Energy and Energex. It is the whole Queensland electricity value chain below transmission in a single holding company: Energex distributes to roughly 1.5 million connections across South East Queensland, Ergon Energy Network distributes across regional Queensland, Ergon Energy Retail is the notified-price retailer for about 760,000 regional customers, Yurika sells energy services and telecommunications, and SPARQ Solutions provides group ICT. That dual role is what makes its API posture worth recording precisely, because the two halves of the business sit on opposite sides of a statutory line. The RETAIL half is a designated Consumer Data Right energy data holder and its implementation is verified live, not claimed: "Ergon Energy Retail" (ABN 11121177802) is listed on the ACCC CDR Register with publicBaseUri https://public.cdr.ergonretail.com.au and productBaseUri
  https://cdr.energymadeeasy.gov.au/ergon, both of which answered HTTP 200 to anonymous, standards-conformant calls on 2026-07-27, returning 36 REGULATED electricity plans and a CDS discovery status of OK. The DISTRIBUTION half - the poles and wires - is not a CDR data holder at all, publishes no developer portal, no open-data API and no machine-readable contract, and has no developer., developers., api., docs. or data. subdomain in DNS on energyq.com.au, ergon.com.au or energex.com.au. Its network data reaches the public as PDF and XLSX planning reports, registration-free but non-programmatic map viewers, and exactly one open-licensed spatial dataset deposited on the Queensland Government''s CKAN portal. The split is the finding: a mandate transplanted from banking produced a real, anonymous, standardised API on the regulated retail side and changed nothing whatsoever on the network side it never touched.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/energy-queensland.png
layout: provider
modified: '2026-07-27'
name: Energy Queensland
nav: Providers
network: true
overview: 'Energy Queensland publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Data Holder Customers API, Data Holder Operations API, Distributed Energy Resources API, and 6 more. Tagged areas include Energy, Australia, Utilities, Electricity, and Grid.


  The Energy Queensland catalog on APIs.io includes 1 Spectral governance ruleset.


  Energy Queensland''s developer surface includes authentication, changelog, API reference, status page, documentation, and 27 more developer resources.'
random_paper: 7
rate_limits:
- limit_count: 15
  name: Energy Queensland Rate Limits
  slug: energy-queensland-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Energy Queensland API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 8
  slug: energy-queensland-rules
scopes:
- name: Energy Queensland Scopes
  scope_count: 13
  slug: energy-queensland-scopes
  summary_line: 13 scopes · authorizationCode
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 13.2
      score: 22.7
      weight: 0.15
    base: 39.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.94
  coverage:
    artifact_dirs: 27
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 55.3
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: AU
      standard: consumer-data-standards
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/energy-queensland/energy-queensland-2026-08-07T164903.png
security:
- kind: authentication
  name: Energy Queensland Authentication
  slug: energy-queensland-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 4 schemes
- kind: domain-security
  name: Energy Queensland Domain Security
  slug: energy-queensland-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Check Ergon Energy Retail CDR availability before calling
  slug: energy-queensland-check-cdr-availability
  url: https://artifacts.apis.io/energy-queensland/skills/energy-queensland-check-cdr-availability.md
- name: Consume Ergon Energy Retail consumer energy data as an accredited CDR recipient
  slug: energy-queensland-consume-accredited-energy-data
  url: https://artifacts.apis.io/energy-queensland/skills/energy-queensland-consume-accredited-energy-data.md
- name: Read Ergon Energy Retail tariff plans
  slug: energy-queensland-read-ergon-tariff-plans
  url: https://artifacts.apis.io/energy-queensland/skills/energy-queensland-read-ergon-tariff-plans.md
slug: energy-queensland
tags:
- Energy
- Australia
- Utilities
- Electricity
- Grid
- Distribution Network
- Energy Retail
- Consumer Data Right
- CDR
- Product Reference Data
- Queensland
- Smart Metering
- Solar
- DER
- Open Data
website: https://www.energyq.com.au/
---
