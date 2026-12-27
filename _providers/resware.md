---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://resware.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.qualia.com/resware/ — a different registrable domain (resware.com -> qualia.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
api_count: 7
apis:
- description: Modeled logical service area for the people and organizations attached to a file - buyers, sellers, lenders, agents, and vendors - and their roles and mappings to partner-side identifiers. Delivered o
  name: ResWare Contacts API
  provenance: modeled
  slug: resware-contacts-api
- description: Modeled logical service area for creating and managing title/escrow files (orders) - the core transaction records that carry file number, property, parties, and status through the closing lifecycle. D
  name: ResWare Files & Orders API
  provenance: modeled
  slug: resware-files-orders-api
- description: Modeled logical service area for retrieving, uploading, and generating documents attached to a file - closing packages, executed documents, and auto-generated forms. In partner integrations this is th
  name: ResWare Documents API
  provenance: modeled
  slug: resware-documents-api
- description: Modeled logical service area for ResWare's action-based tasks and multi-directional workflow steps that drive a file through its lifecycle - creating, completing, and querying tasks. Delivered over Re
  name: ResWare Tasks API
  provenance: modeled
  slug: resware-tasks-api
- description: Modeled logical service area for escrow accounting - trust ledgers, receipts and disbursements, reconciliation, and remittance data tied to a file. Delivered over ResWare's gated SOAP/XML (WCF) partne
  name: ResWare Accounting API
  provenance: modeled
  slug: resware-accounting-api
- description: Modeled logical service area for reading and writing notes and activity entries on a file, used by partners to post status updates and messages back into ResWare. Delivered over ResWare's gated SOAP/X
  name: ResWare Notes API
  provenance: modeled
  slug: resware-notes-api
- description: Modeled logical service area for ResWare's partner-integration framework - the proxy/partner web-service messages that exchange orders, documents, and status with external vendors (signing/RON, record
  name: ResWare Partners API
  provenance: modeled
  slug: resware-partners-api
artifact_total: 8
common:
- group: other
  title: Qualia
  type: ParentCompany
  url: https://apis.io/providers/qualia-title/
- group: auth
  href: https://artifacts.apis.io/resware/security/resware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resware-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qualia-labs
- group: company
  title: ''
  type: Website
  url: https://resware.com
- group: company
  title: ''
  type: Website
  url: https://www.qualia.com/resware/
- group: docs
  title: ''
  type: Documentation
  url: https://www.qualia.com/resware-integrations/
- group: start
  title: ''
  type: SupportPortal
  url: https://knowledge.resware.com
- group: operate
  title: ''
  type: Contact
  url: mailto:sales@adeptivesw.com
created: '2026-07-04'
description: ResWare is customizable title and escrow production software for real estate closings, originally built by Adeptive Software Corporation and acquired by Qualia Labs in December 2020 (now shipping as ResWare 10 within the Qualia ecosystem). It is an on-premises, workflow-driven platform covering title and escrow production, document management and auto-generation, secure communications, and escrow accounting. ResWare exposes an integration API to partners and customers that is historically a SOAP/XML web-service API (built on Windows Communication Foundation / WCF, Microsoft binary protocol by default with Basic Authentication available on request), complemented by newer REST APIs for document handling. There is no public, self-serve developer portal - API access is gated behind a partner/integration program and an "API assistance" package (developer support hours, REST/WCF code samples, and documentation), with pricing on request via sales@adeptivesw.com. The logical service
  areas below are modeled from partner-integration behavior; ResWare publishes no public API reference or OpenAPI, so no REST surface is fabricated here.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/resware.png
layout: provider
modified: '2026-07-25'
name: ResWare
nav: Providers
network: true
overview: 'ResWare is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Title, Escrow, Real Estate, Closing, and Title Production.


  ResWare''s developer surface includes documentation and 7 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.18
  coverage:
    artifact_dirs: 3
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/resware/resware-2026-09-02T153614.png
security:
- kind: domain-security
  name: ResWare Domain Security
  slug: resware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resware
tags:
- Title
- Escrow
- Real Estate
- Closing
- Title Production
- SOAP
- XML
- WCF
- Partner API
- Gated
- Qualia
website: https://resware.com
---
