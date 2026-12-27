---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Powershop Agentic Access
  operation_count: 27
  slug: powershop-agentic-access
  summary_line: 27 operations
api_count: 2
apis:
- baseURL: https://cdr.energymadeeasy.gov.au/powershop/cds-au/v1
  baseurl_source: declared
  description: Data Holder Customer endpoints
  name: Powershop Data Holder Customers API
  slug: powershop-data-holder-customers-api
- baseURL: https://cdr.energymadeeasy.gov.au/powershop/cds-au/v1
  baseurl_source: declared
  description: Data Holder Operations endpoints
  name: Powershop Data Holder Operations API
  slug: powershop-data-holder-operations-api
- baseURL: https://cdr.energymadeeasy.gov.au/powershop/cds-au/v1
  baseurl_source: declared
  description: Distributed Energy Resource endpoints
  name: Powershop Distributed Energy Resources API
  slug: powershop-distributed-energy-resources-api
- baseURL: https://cdr.energymadeeasy.gov.au/powershop/cds-au/v1
  baseurl_source: declared
  description: Electricity Service Point endpoints
  name: Powershop Electricity Service Points API
  slug: powershop-electricity-service-points-api
- baseURL: https://cdr.energymadeeasy.gov.au/powershop/cds-au/v1
  baseurl_source: declared
  description: Electricity Usage endpoints
  name: Powershop Electricity Usage API
  slug: powershop-electricity-usage-api
- baseURL: https://cdr.energymadeeasy.gov.au/powershop/cds-au/v1
  baseurl_source: declared
  description: Energy Account Balance endpoints
  name: Powershop Energy Account Balances API
  slug: powershop-energy-account-balances-api
- baseURL: https://cdr.energymadeeasy.gov.au/powershop/cds-au/v1
  baseurl_source: declared
  description: Energy Account Billing endpoints
  name: Powershop Energy Account Billing API
  slug: powershop-energy-account-billing-api
- baseURL: https://cdr.energymadeeasy.gov.au/powershop/cds-au/v1
  baseurl_source: declared
  description: Energy Account endpoints
  name: Powershop Energy Accounts API
  slug: powershop-energy-accounts-api
- baseURL: https://cdr.energymadeeasy.gov.au/powershop/cds-au/v1
  baseurl_source: declared
  description: Energy Plan endpoints
  name: Powershop Energy Plans API
  slug: powershop-energy-plans-api
artifact_total: 19
collections:
- collection_type: open
  name: CDR Common API
  slug: open-powershop-cdr-common-api
- collection_type: open
  name: CDR Energy API
  slug: open-powershop-cdr-energy-api
common:
- group: other
  href: https://artifacts.apis.io/powershop/capabilities/powershop-capability-edges.yml
  title: Powershop Business Capability Map
  type: CapabilityMap
  url: capabilities/powershop-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/powershop/skills/powershop-lookup-energy-plans.md
  title: ''
  type: AgentSkill
  url: skills/powershop-lookup-energy-plans.md
- group: agent
  href: https://artifacts.apis.io/powershop/skills/powershop-check-cdr-status.md
  title: ''
  type: AgentSkill
  url: skills/powershop-check-cdr-status.md
- group: agent
  href: https://artifacts.apis.io/powershop/skills/powershop-share-consumer-energy-data.md
  title: ''
  type: AgentSkill
  url: skills/powershop-share-consumer-energy-data.md
- group: agent
  href: https://artifacts.apis.io/powershop/agentic-access/powershop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/powershop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/powershop/security/powershop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powershop-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/powershop/authentication/powershop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/powershop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/powershop/scopes/powershop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/powershop-scopes.yml
- group: design
  href: https://artifacts.apis.io/powershop/conventions/powershop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/powershop-conventions.yml
- group: design
  href: https://artifacts.apis.io/powershop/errors/powershop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/powershop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/powershop/lifecycle/powershop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/powershop-lifecycle.yml
- group: operate
  title: CDS Discovery Status endpoint — Powershop's only status surface, mandated by the Consumer Data Standards
  type: StatusPage
  url: https://public.cdr.powershop.com.au/cds-au/v1/discovery/status
- group: operate
  title: Consumer Data Standards versioning and obsolescence policy — binding on Powershop by regulation
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#versioning
- group: operate
  href: https://artifacts.apis.io/powershop/changelog/powershop-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/powershop-changelog.yml
- group: design
  href: https://artifacts.apis.io/powershop/conformance/powershop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/powershop-conformance.yml
- group: design
  href: https://artifacts.apis.io/powershop/data-model/powershop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/powershop-data-model.yml
- group: agent
  href: https://artifacts.apis.io/powershop/mcp/powershop-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/powershop-mcp.yml
- group: agent
  href: https://artifacts.apis.io/powershop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/powershop/llms/powershop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/powershop-llms.txt
- group: other
  href: https://artifacts.apis.io/powershop/overlays/powershop-cdr-energy-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/powershop-cdr-energy-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/powershop/overlays/powershop-cdr-common-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/powershop-cdr-common-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/powershop/packages/powershop-packages.yml
  title: ''
  type: Packages
  url: packages/powershop-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.powershop.com.au/
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#energy-apis
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#common-apis
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.powershop.com.au/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.powershop.com.au/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.powershop.com.au/help-centre
- group: company
  title: ''
  type: Blog
  url: https://www.powershop.com.au/energy-insights
- group: commercial
  title: ''
  type: Pricing
  url: https://www.powershop.com.au/energy-rates-and-prices
- group: start
  title: ''
  type: SignUp
  url: https://www.powershop.com.au/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.powershop.com.au/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.powershop.com.au/privacy-policy/cdr-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.powershop.com.au/powershop-and-shell
- group: start
  title: ''
  type: Registry
  url: https://api.cdr.gov.au/cdr-register/v1/energy/data-holders/brands/summary
- group: docs
  title: ''
  type: Documentation
  url: https://www.cdr.gov.au/rollout/cdr-energy-sector
- group: docs
  title: ''
  type: Specification
  url: https://consumerdatastandardsaustralia.github.io/standards/
created: '2026-07-27'
description: 'Powershop is an Australian retail energy brand selling electricity in New South Wales, Victoria, south-east Queensland and South Australia, and gas in New South Wales and Victoria. It is operated by Powershop Australia Pty Ltd (ABN 41 154 914 075), a wholly owned Shell Energy Australia business since Shell completed its acquisition from Meridian Energy in February 2022. Powershop sits at the retail end of the energy value chain — it buys wholesale, bills the customer, and owns the customer relationship — and is known for its "Powerpacks" prepay purchasing model, GreenPower add-on, and EV Day/EV Night plans. Its API posture is entirely regulatory, not commercial: Powershop publishes NO first-party developer portal, no API keys, and no self-serve documentation, and has publicly said since 2017 that it has no public API. What it does have is a verified Consumer Data Right (CDR) energy implementation. Powershop is a designated CDR energy data holder listed live on the ACCC CDR
  Register with a public base URI of https://public.cdr.powershop.com.au, which returns standards-conformant Consumer Data Standards responses for /cds-au/v1/discovery/status and /cds-au/v1/discovery/outages without authentication. Its Generic Tariff (plan) data is served openly and anonymously from the Australian Energy Regulator''s Energy Made Easy CDR host, where 482 Powershop electricity and gas plans are retrievable with no credentials at all. The customer-level data the mandate actually exists to unlock — accounts, billing, invoices, payment schedules, concessions, plus AEMO-sourced metering, NMI standing and DER register data — is real, documented, and reachable only by an accredited data recipient acting on an authenticated consumer consent. Open tariff data, closed consumer data: a mandate that was implemented, not merely claimed.'
image: https://www.powershop.com.au/powershop-logo.png
layout: provider
modified: '2026-07-27'
name: Powershop
nav: Providers
network: true
overview: 'Powershop publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Data Holder Customers API, Data Holder Operations API, Distributed Energy Resources API, and 6 more. Tagged areas include Energy, Australia, Utilities, Electricity, and Gas.


  The Powershop catalog on APIs.io includes 1 Spectral governance ruleset.


  Powershop''s developer surface includes authentication, changelog, API reference, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Powershop API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 8
  slug: powershop-rules
scopes:
- name: Powershop Scopes
  scope_count: 11
  slug: powershop-scopes
  summary_line: 11 scopes
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 13.2
      score: 26.4
      weight: 0.15
    base: 40.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.86
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 48.7
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 42.9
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
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/powershop/powershop-2026-08-17T124837.png
security:
- kind: authentication
  name: Powershop Authentication
  slug: powershop-authentication
  summary_line: oauth2/openIdConnect/mutualTLS · 0 schemes
- kind: domain-security
  name: Powershop Domain Security
  slug: powershop-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: Check Powershop CDR availability before sharing data
  slug: powershop-check-cdr-status
  url: https://artifacts.apis.io/powershop/skills/powershop-check-cdr-status.md
- name: Look up Powershop energy plans (CDR Generic Tariff)
  slug: powershop-lookup-energy-plans
  url: https://artifacts.apis.io/powershop/skills/powershop-lookup-energy-plans.md
- name: Share Powershop consumer energy data as an accredited data recipient
  slug: powershop-share-consumer-energy-data
  url: https://artifacts.apis.io/powershop/skills/powershop-share-consumer-energy-data.md
slug: powershop
tags:
- Energy
- Australia
- Utilities
- Electricity
- Gas
- Consumer Data Right
- Energy Retail
- Smart Metering
- Solar
- Tariffs
- Open Data
website: https://www.powershop.com.au/
---
