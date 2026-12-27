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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 25.7
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Standards for Carrier APIs
  name: NMFTA Carrier API Standards API
  slug: nmfta-carrier-api-standards-api
- description: Endpoints for uploading, and managing supporting documents.
  name: NMFTA Document Management API
  slug: nmfta-document-management-api
- description: Pull shipment events
  name: NMFTA Events API
  slug: nmfta-events-api
- description: The In Transit Visibility API API from NMFTA — 0 operation(s) for in transit visibility api.
  name: NMFTA In Transit Visibility API
  slug: nmfta-in-transit-visibility-api-api
- description: Endpoints for creating, retrieving, and managing invoices.
  name: NMFTA Invoice Management API
  slug: nmfta-invoice-management-api
- description: Access freight charges information
  name: NMFTA Preliminary Freight Charges API
  slug: nmfta-preliminary-freight-charges-api
- description: Standards for the FTL Rate Quote API
  name: NMFTA Rate Quote API Standards API
  slug: nmfta-rate-quote-api-standards-api
- description: Manage webhook subscriptions
  name: NMFTA Subscriptions API
  slug: nmfta-subscriptions-api
- description: Webhook management and testing
  name: NMFTA Webhooks API
  slug: nmfta-webhooks-api
artifact_total: 27
collections:
- collection_type: open
  name: Electronic Bill Of Lading API
  slug: open-nmfta-dsdc-ftl-ebol
- collection_type: open
  name: In-Transit Visibility API
  slug: open-nmfta-dsdc-ftl-in-transit-visibility
- collection_type: open
  name: Invoice & Document API
  slug: open-nmfta-dsdc-ftl-invoice-and-documents
- collection_type: open
  name: Rate Quote API
  slug: open-nmfta-dsdc-ftl-rate-quote
- collection_type: open
  name: Electronic Bill Of Lading Service
  slug: open-nmfta-dsdc-ltl-ebol-2.1
- collection_type: open
  name: Preliminary Freight Charges (PFC) API
  slug: open-nmfta-dsdc-ltl-preliminary-freight-charges
common:
- group: auth
  href: https://artifacts.apis.io/nmfta/security/nmfta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nmfta-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://nmfta.org/news-resources/blog/
- group: company
  title: ''
  type: Website
  url: https://www.nmfta.org/
- group: other
  href: https://artifacts.apis.io/nmfta/capabilities/nmfta-capability-edges.yml
  title: NMFTA Business Capability Map
  type: CapabilityMap
  url: capabilities/nmfta-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/dsdcapis/less-than-truckload/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/dsdcapis/less-than-truckload/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/dsdcapis/less-than-truckload/blob/main/CONTRIBUTING.md
- group: start
  title: ''
  type: Portal
  url: https://nmfta.org/
- group: docs
  title: ''
  type: Specification
  url: https://dsdc.nmfta.org/apis
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dsdcapis
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/dsdcapis
- group: other
  title: ''
  type: WorkingGroups
  url: https://dsdc.nmfta.org/digital-ltl-council
- group: other
  title: ''
  type: Contributing
  url: https://dsdc.nmfta.org/contributor-agreement-form
- group: company
  title: ''
  type: News
  url: https://dsdc.nmfta.org/news
- group: other
  title: ''
  type: Events
  url: https://nmfta.org/nmfta-event/2026-dsdc-membership-meeting/
- group: operate
  title: ''
  type: Contact
  url: mailto:dsdc@nmfta.org
- group: other
  href: https://artifacts.apis.io/nmfta/governance/nmfta-governance.yml
  title: ''
  type: Governance
  url: governance/nmfta-governance.yml
- group: other
  href: https://artifacts.apis.io/nmfta/taxonomy/nmfta-taxonomy.yml
  title: ''
  type: Taxonomy
  url: taxonomy/nmfta-taxonomy.yml
- group: other
  href: https://artifacts.apis.io/nmfta/companies/nmfta-companies.yml
  title: ''
  type: Companies
  url: companies/nmfta-companies.yml
- group: other
  href: https://artifacts.apis.io/nmfta/adoption/nmfta-adoption.yml
  title: ''
  type: Adoption
  url: adoption/nmfta-adoption.yml
- group: other
  href: https://artifacts.apis.io/nmfta/leads/nmfta-new-company-leads.yml
  title: ''
  type: Leads
  url: leads/nmfta-new-company-leads.yml
- group: other
  href: https://artifacts.apis.io/nmfta/repositories/nmfta-repositories.yml
  title: ''
  type: Repositories
  url: repositories/nmfta-repositories.yml
- group: other
  href: https://artifacts.apis.io/nmfta/contributors/nmfta-contributors.yml
  title: ''
  type: Contributors
  url: contributors/nmfta-contributors.yml
created: '2026-08-03'
description: 'The National Motor Freight Traffic Association (NMFTA) is the nonprofit membership body that has set the standards for North American freight since 1956, and through its Digital Standards Development Council (DSDC) it publishes that industry agreement as open OpenAPI contracts. Two councils sit under the DSDC — the Digital LTL Council, founded November 2020, and the Digital FTL Council, which absorbed the Scheduling Standards Consortium — and between them they turn the paper artifacts of trucking into machine-readable APIs: the electronic bill of lading, the rate quote, the invoice and supporting documents, in-transit visibility, appointment scheduling, book and tender, and preliminary freight charges. For most of NMFTA''s history its standards were classification and coding — the NMFC freight classification, ClassIT+, SCAC carrier codes, SPLC location codes — and the DSDC is the same institution doing the same job for the API layer. It is one of the clearest examples of an
  old, mandate-free trade association choosing specifications-as-code over another PDF behind a membership wall, and the gap between what its website advertises as released and what its public repositories actually contain is the most interesting thing about it.'
features:
- 'Host: NMFTA, founded 1956; DSDC is a division, not a separate entity'
- 'Councils: Digital LTL (November 2020) and Digital FTL (absorbed the Scheduling Standards Consortium)'
- 'APIs advertised: 10 across the two councils'
- 'Specifications in public repositories: 5 of 10'
- 'GitHub repositories: 6, two of which are named test repositories'
- 'Contributors: 5 humans, 123 total contributions'
- 'Participating companies published as logos: 32'
- 'Participants already in the API Evangelist network: 15'
- 'Regulatory mandate: none — adoption earned on cost and friction'
- 'Server declarations across all six harvested specifications: zero'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nmfta.png
layout: provider
modified: '2026-10-06'
name: NMFTA
nav: Providers
network: true
overview: 'NMFTA publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Carrier API Standards API, Document Management API, Events API, and 6 more. Tagged areas include API Standards, DSDC, Digital FTL Council, Digital LTL Council, and Freight.


  The NMFTA catalog on APIs.io includes 1 Spectral governance ruleset.


  NMFTA''s developer surface includes engineering blog, developer portal, product news, and 20 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: NMFTA API Rules
  rule_count: 48
  severity_counts:
    error: 38
    hint: 0
    info: 6
    warn: 4
  slug: nmfta-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.94
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 46.2
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 21.9
  provenance:
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nmfta/nmfta-2026-08-07T185355.png
security:
- kind: domain-security
  name: NMFTA Domain Security
  slug: nmfta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nmfta
tags:
- API Standards
- DSDC
- Digital FTL Council
- Digital LTL Council
- Freight
- Full Truckload
- LTL
- Logistics
- NMFTA
- OpenAPI
- Standards
- Standards Body
- Supply Chain
- Transportation
- Trucking
website: https://www.nmfta.org/
---
