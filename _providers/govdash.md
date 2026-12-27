---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 7
asyncapis:
- description: Generated AsyncAPI view of GovDash's documented outbound webhook events for Opportunity lifecycle changes. Event names, delivery mechanism (Svix), and signature verification are taken verbatim from ht
  name: GovDash Webhooks
  slug: govdash-webhooks-asyncapi
- description: ''
  name: Govdash Webhooks
  slug: govdash-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/govdash/plans/govdash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/govdash-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://govdash.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.govdash.com/docs
- group: operate
  title: ''
  type: Support
  url: https://support.govdash.com
- group: company
  title: ''
  type: Blog
  url: https://www.govdash.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.govdash.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.govdash.com/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://dashboard.govdash.us/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.govdash.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.govdash.com/pages/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.govdash.com/vulnerability-report
- group: auth
  title: ''
  type: Compliance
  url: https://www.govdash.com/security
- group: agent
  href: https://artifacts.apis.io/govdash/llms/govdash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/govdash-llms.txt
- group: agent
  href: https://artifacts.apis.io/govdash/well-known/govdash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/govdash-well-known.yml
- group: design
  href: https://artifacts.apis.io/govdash/asyncapi/govdash-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/govdash-webhooks.yml
- group: docs
  href: https://artifacts.apis.io/govdash/asyncapi/govdash-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/govdash-webhooks-asyncapi.yml
- group: auth
  href: https://artifacts.apis.io/govdash/security/govdash-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/govdash-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/govdash/security/govdash-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/govdash-trust-center.yml
- group: design
  href: https://artifacts.apis.io/govdash/conformance/govdash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/govdash-conformance.yml
- group: auth
  href: https://artifacts.apis.io/govdash/security/govdash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govdash-domain-security.yml
- group: design
  href: https://artifacts.apis.io/govdash/lifecycle/govdash-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/govdash-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/govdash/terms/govdash-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/govdash-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/govdash/privacy/govdash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/govdash-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/govdash/compliance/govdash-compliance.yml
  title: ''
  type: Attestations
  url: compliance/govdash-compliance.yml
- group: other
  href: https://artifacts.apis.io/govdash/eligibility/govdash-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/govdash-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/govdash/data-license/govdash-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/govdash-data-license.yml
created: '2026-07-17'
description: GovDash is an end-to-end AI platform for government contracting (GovCon), helping companies discover, capture, price, propose, and manage federal, state, local, and education contracts. Its product suite spans Discover (automated bid matching from SAM.gov, GSA eBuy, GovWin, PIEE, and SLED portals), Capture (a GovCon CRM and pipeline), Pricer, Proposal (compliant proposal generation), and Contract lifecycle management, unified by Dash, an AI agent that synthesizes data and executes workflows. GovDash is FedRAMP Ready / Moderate-equivalent, NIST SP 800-53 and DFARS 252.204-7012 aligned for CUI, and integrates with Salesforce, SharePoint, Okta/Google SSO, Slack, and Microsoft Office. It exposes outbound webhooks (Svix) for opportunity lifecycle events. Founded 2021 (YC W22); raised a $30M Series B in January 2026.
finops:
- has_sources: true
  method: derived
  name: Govdash Finops
  primary_unit: ''
  service_category: ''
  slug: govdash-finops
  template: true
image: https://www.govdash.com/opengraph-image?f0fc2d766b3d3aad
layout: provider
modified: '2026-07-19'
name: Govdash
nav: Providers
network: true
overview: 'Govdash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Government Contracting, GovCon, Artificial Intelligence, and Proposal Management.


  The Govdash catalog on APIs.io includes 2 event-driven AsyncAPI specifications.


  Govdash''s developer surface includes documentation, support, engineering blog, pricing, signup flow, and 21 more developer resources.'
plans:
- name: Govdash Plans Pricing
  plan_count: 3
  slug: govdash-plans-pricing
random_paper: 28
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 13.3
      score: 27.9
      weight: 0.15
    base: 41.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.4
  coverage:
    artifact_dirs: 21
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 16.7
  previous_composite: 43.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/govdash/govdash-2026-07-25T220126.png
security:
- kind: domain-security
  name: Govdash Domain Security
  slug: govdash-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Govdash Vulnerability Disclosure
  slug: govdash-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Govdash Trust Center
  slug: govdash-trust-center
  summary_line: FedRAMP Moderate Equivalency, FedRAMP Ready (fedramp.gov Marketplace), NIST SP 800-53 (Moderate baseline aligned), DFARS 252.204-7012, CMMC (referenced)
slug: govdash
tags:
- Company
- Government Contracting
- GovCon
- Artificial Intelligence
- Proposal Management
- Capture Management
- Public Sector
- Enterprise
website: https://govdash.com
---
