---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 12
  human_in_the_loop: 1
  name: n3rgy Agentic Access
  operation_count: 26
  slug: n3rgy-agentic-access
  summary_line: 26 operations · 12 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api-v2.data.n3rgy.com
  baseurl_source: declared
  description: The Create Export Profiles API from n3rgy — 1 operation(s) for create export profiles.
  name: n3rgy Create Export Profiles API
  slug: n3rgy-create-export-profiles-api
- baseURL: https://api-v2.data.n3rgy.com
  baseurl_source: declared
  description: The Customer Service API V2 API from n3rgy — 1 operation(s) for customer service api v2.
  name: n3rgy Customer Service API V2 API
  slug: n3rgy-customer-service-api-v2-api
- baseURL: https://api-v2.data.n3rgy.com
  baseurl_source: declared
  description: The Find Mpxn API from n3rgy — 2 operation(s) for find mpxn.
  name: n3rgy Find Mpxn API
  slug: n3rgy-find-mpxn-api
- baseURL: https://api-v2.data.n3rgy.com
  baseurl_source: declared
  description: The Get Update Frequencies API from n3rgy — 1 operation(s) for get update frequencies.
  name: n3rgy Get Update Frequencies API
  slug: n3rgy-get-update-frequencies-api
- baseURL: https://api-v2.data.n3rgy.com
  baseurl_source: declared
  description: The Internal API from n3rgy — 1 operation(s) for internal.
  name: n3rgy Internal API
  slug: n3rgy-internal-api
- baseURL: https://api-v2.data.n3rgy.com
  baseurl_source: declared
  description: The Mpxn API from n3rgy — 3 operation(s) for mpxn.
  name: n3rgy Mpxn API
  slug: n3rgy-mpxn-api
- baseURL: https://api-v2.data.n3rgy.com
  baseurl_source: declared
  description: The Push API from n3rgy — 2 operation(s) for push.
  name: n3rgy Push API
  slug: n3rgy-push-api
- baseURL: https://api-v2.data.n3rgy.com
  baseurl_source: declared
  description: The Read Inventory API from n3rgy — 1 operation(s) for read inventory.
  name: n3rgy Read Inventory API
  slug: n3rgy-read-inventory-api
- baseURL: https://api-v2.data.n3rgy.com
  baseurl_source: declared
  description: The Reset All Update Frequencies API from n3rgy — 1 operation(s) for reset all update frequencies.
  name: n3rgy Reset All Update Frequencies API
  slug: n3rgy-reset-all-update-frequencies-api
- baseURL: https://api-v2.data.n3rgy.com
  baseurl_source: declared
  description: The Set Defaults API from n3rgy — 1 operation(s) for set defaults.
  name: n3rgy Set Defaults API
  slug: n3rgy-set-defaults-api
- baseURL: https://api-v2.data.n3rgy.com
  baseurl_source: declared
  description: The Set Meter Update Frequency API from n3rgy — 1 operation(s) for set meter update frequency.
  name: n3rgy Set Meter Update Frequency API
  slug: n3rgy-set-meter-update-frequency-api
- baseURL: https://api-v2.data.n3rgy.com
  baseurl_source: declared
  description: The Update Now API from n3rgy — 1 operation(s) for update now.
  name: n3rgy Update Now API
  slug: n3rgy-update-now-api
- baseURL: https://api-v2.data.n3rgy.com
  baseurl_source: declared
  description: The Upload API from n3rgy — 4 operation(s) for upload.
  name: n3rgy Upload API
  slug: n3rgy-upload-api
artifact_total: 32
asyncapis:
- description: ''
  name: N3Rgy Push Notifications Webhooks
  slug: n3rgy-push-notifications-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/n3rgy/plans/n3rgy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/n3rgy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/n3rgy/rate-limits/n3rgy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/n3rgy-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.n3rgy.com/feed/
- group: other
  href: https://artifacts.apis.io/n3rgy/capabilities/n3rgy-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/n3rgy-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/n3rgy/overlays/n3rgy-customer-service-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/n3rgy-customer-service-api-v2-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/n3rgy/mcp/n3rgy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/n3rgy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/n3rgy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/n3rgy/agentic-access/n3rgy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/n3rgy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/n3rgy/security/n3rgy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/n3rgy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/n3rgy/authentication/n3rgy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/n3rgy-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.n3rgy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://customer-api-user-manuals.data.n3rgy.com/
- group: start
  title: ''
  type: SignUp
  url: https://data.n3rgy.com/business-sign-up
- group: start
  title: ''
  type: Login
  url: https://www.n3rgy.com/business-login/
- group: start
  title: ''
  type: Portal
  url: https://data.n3rgy.com/consumer-login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.n3rgy.com/business/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.n3rgy.com/wp-content/uploads/2023/04/N3rgyDataLimited.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.n3rgy.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.n3rgy.com/contact-us/
- group: company
  title: ''
  type: About
  url: https://www.n3rgy.com/about-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/n3rgy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://customer-api-user-manuals.data.n3rgy.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.n3rgy.com/support/home
- group: build
  href: https://artifacts.apis.io/n3rgy/packages/n3rgy-packages.yml
  title: ''
  type: Packages
  url: packages/n3rgy-packages.yml
- group: agent
  href: https://artifacts.apis.io/n3rgy/well-known/n3rgy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/n3rgy-well-known.yml
- group: agent
  href: https://artifacts.apis.io/n3rgy/llms/n3rgy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/n3rgy-llms.txt
- group: design
  href: https://artifacts.apis.io/n3rgy/conformance/n3rgy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/n3rgy-conformance.yml
- group: design
  href: https://artifacts.apis.io/n3rgy/lifecycle/n3rgy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/n3rgy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/n3rgy/changelog/n3rgy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/n3rgy-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/n3rgy/terms/n3rgy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/n3rgy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/n3rgy/privacy/n3rgy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/n3rgy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/n3rgy/eligibility/n3rgy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/n3rgy-eligibility.yml
created: '2026-07-27'
description: 'n3rgy data limited is a United Kingdom smart-energy data platform, registered in England (No. 11712674) and owned by Smart Metering Systems Ltd. It sits between Great Britain''s mandated smart-metering infrastructure — the DCC network, SMETS2 home area networks (HANs), and the ESME/GSME electricity and gas meters behind them — and the organisations that want to read from it, letting a business collect consumption, production, and tariff data for a property (addressed by MPAN/MPRN, collectively MPxN) once the occupant has granted consent, without that business having to become a DCC user in its own right. Its API posture is public in documentation and closed in access: a genuinely anonymous MkDocs developer guide and a complete OpenAPI 3.0.1 contract for the Customer Service API V2 are served to anyone, while every operation is x-api-key gated and live keys must be enabled by the n3rgy back office after a business sign-up. Britain mandated the metering infrastructure, not a
  consumer data right, so nothing here is a Consumer Data Right or Green Button implementation — n3rgy publishes no open grid or market data at all, and the formerly public consumer API is, by the company''s own statement, no longer available.'
examples:
- key_count: 1
  name: n3rgy Error Bad Request Example
  slug: n3rgy-error-bad-request-example
- key_count: 1
  name: n3rgy Error Forbidden Example
  slug: n3rgy-error-forbidden-example
- key_count: 3
  name: n3rgy Push Configuration Request Example
  slug: n3rgy-push-configuration-request-example
- key_count: 2
  name: n3rgy Push Configuration Response Example
  slug: n3rgy-push-configuration-response-example
- key_count: 3
  name: n3rgy Push Status Response Example
  slug: n3rgy-push-status-response-example
- key_count: 6
  name: n3rgy Retrieve Consented Mpxns Empty Example
  slug: n3rgy-retrieve-consented-mpxns-empty-example
- key_count: 6
  name: n3rgy Retrieve Consented Mpxns Example
  slug: n3rgy-retrieve-consented-mpxns-example
finops:
- has_sources: true
  method: derived
  name: n3rgy Finops
  primary_unit: ''
  service_category: ''
  slug: n3rgy-finops
  template: true
image: https://www.n3rgy.com/wp-content/uploads/2023/03/Group.png
layout: provider
modified: '2026-10-06'
name: n3rgy
nav: Providers
network: true
overview: 'n3rgy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Create Export Profiles API, Customer Service API V2 API, Find Mpxn API, and 10 more. Tagged areas include Energy, United Kingdom, Utilities, Smart Metering, and Electricity.


  The n3rgy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  n3rgy''s developer surface includes authentication, documentation, signup flow, developer portal, pricing, support, changelog, and 25 more developer resources.'
plans:
- name: n3rgy Plans Pricing
  plan_count: 4
  slug: n3rgy-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: n3rgy Rate Limits
  slug: n3rgy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: n3rgy API Rules
  rule_count: 61
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 16
  slug: n3rgy-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 13.2
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.04
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 66.6
    developer_ergonomics: 35.1
    discoverability: 66.1
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 32.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/n3rgy/n3rgy-2026-08-07T184554.png
security:
- kind: authentication
  name: n3rgy Authentication
  slug: n3rgy-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: n3rgy Domain Security
  slug: n3rgy-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: Run a DCC device inventory across a portfolio of properties
  slug: n3rgy-check-estate-inventory
- name: Unblock a property whose update frequencies are set to never
  slug: n3rgy-fix-never-update-frequency
- name: Pull half-hourly consumption for a consented property
  slug: n3rgy-pull-property-consumption
- name: Subscribe to push notifications instead of polling
  slug: n3rgy-subscribe-push-notifications
slug: n3rgy
tags:
- Energy
- United Kingdom
- Utilities
- Smart Metering
- Electricity
- Gas
- Smart Meter Data
- Consent
- Metering
- Energy Data
website: https://www.n3rgy.com/
---
