---
access_model:
  confidence: medium
  gated: private
  gated_source:
  - tag:No Public API
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Pixieset Agentic Access
  operation_count: 22
  slug: pixieset-agentic-access
  summary_line: 22 operations · 3 acting
api_count: 1
apis:
- baseURL: https://studio.pixieset.com/api/v1
  baseurl_source: declared
  description: Client and lead CRM records.
  name: Pixieset Clients API
  provenance: unpublished
  slug: pixieset-clients-api
- baseURL: https://studio.pixieset.com/api/v1
  baseurl_source: declared
  description: Gallery collections, access, and downloads.
  name: Pixieset Collections API
  provenance: unpublished
  slug: pixieset-collections-api
- baseURL: https://studio.pixieset.com/api/v1
  baseurl_source: declared
  description: Contracts and contract templates.
  name: Pixieset Contracts API
  provenance: unpublished
  slug: pixieset-contracts-api
- baseURL: https://studio.pixieset.com/api/v1
  baseurl_source: declared
  description: Invoices and payments.
  name: Pixieset Invoices API
  provenance: unpublished
  slug: pixieset-invoices-api
- baseURL: https://studio.pixieset.com/api/v1
  baseurl_source: declared
  description: Bookable session types, scheduling, and availability.
  name: Pixieset Sessions API
  provenance: unpublished
  slug: pixieset-sessions-api
artifact_total: 15
collections:
- collection_type: open
  name: Pixieset Studio & Gallery API (Modeled, Unofficial) Clients API
  slug: open-pixieset-clients-api
- collection_type: open
  name: Pixieset Studio & Gallery API (Modeled, Unofficial) Clients Collections API
  slug: open-pixieset-collections-api
- collection_type: open
  name: Pixieset Studio & Gallery API (Modeled, Unofficial) Clients Contracts API
  slug: open-pixieset-contracts-api
- collection_type: open
  name: Pixieset Studio & Gallery API (Modeled, Unofficial) Clients Invoices API
  slug: open-pixieset-invoices-api
- collection_type: open
  name: Pixieset Studio & Gallery API (Modeled, Unofficial) Clients Sessions API
  slug: open-pixieset-sessions-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.pixieset.com/feed/
- group: other
  href: https://artifacts.apis.io/pixieset/capabilities/pixieset-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/pixieset-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pixieset/agentic-access/pixieset-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pixieset-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pixieset/security/pixieset-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixieset-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pixieset/authentication/pixieset-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pixieset-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pixieset
- group: company
  title: ''
  type: Website
  url: https://pixieset.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.pixieset.com/hc/en-us
- group: commercial
  href: https://artifacts.apis.io/pixieset/plans/pixieset-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pixieset-plans-pricing.yml
created: '2026-07-04'
description: Pixieset is an all-in-one photography business platform - client galleries, a store for print/digital sales, a website builder, a mobile gallery app, and Studio Manager (CRM, booking, invoicing, contracts, questionnaires) - used by hundreds of thousands of photographers. Pixieset does not publish a public or partner developer API, does not run a developer program, and has no self-serve API keys or OAuth signup; there is no official API reference, SDK, or webhook system for third parties. The product itself is powered internally by two session-cookie-authenticated web APIs (a Studio API at studio.pixieset.com/api/v1 for business management and a Gallery API at galleries.pixieset.com/api/v1 for gallery delivery and e-commerce) that Pixieset's own web app calls, and which an independent developer has reverse-engineered and published as unofficial, unaffiliated documentation (111+ endpoints). This entry documents that real access model honestly - no public API exists, and the endpoint
  shapes below are modeled from that third-party reverse-engineering effort, not from any Pixieset-published reference - treat them as unverified and subject to change or removal without notice.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pixieset.png
layout: provider
modified: '2026-10-06'
name: Pixieset
nav: Providers
network: true
overview: 'Pixieset publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Clients API, Collections API, and Contracts API. Tagged areas include Photography, Client Galleries, Studio Management, CRM, and Booking.


  The Pixieset catalog on APIs.io includes 1 Spectral governance ruleset.


  Pixieset''s developer surface includes authentication, documentation, and 7 more developer resources.'
plans:
- name: Pixieset Plans Pricing
  plan_count: 8
  slug: pixieset-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Pixieset API Rules
  rule_count: 59
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 4
  slug: pixieset-rules
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 25.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.03
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 39.5
    developer_ergonomics: 28.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 23.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pixieset/pixieset-2026-09-02T151341.png
security:
- kind: authentication
  name: Pixieset Authentication
  slug: pixieset-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pixieset Domain Security
  slug: pixieset-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: pixieset
tags:
- Photography
- Client Galleries
- Studio Management
- CRM
- Booking
- Invoicing
- Contracts
website: https://pixieset.com
---
