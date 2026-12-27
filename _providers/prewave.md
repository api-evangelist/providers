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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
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
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 2
  name: Prewave Agentic Access
  operation_count: 117
  slug: prewave-agentic-access
  summary_line: 117 operations · 46 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: 🆕 NEW - Retrieve actions (tasks/work items), action types, and action statuses for supplier relationships, compliance reviews, and operational activities. Available from February 2026.
  name: Prewave Actions API
  slug: prewave-actions-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Endpoints for retrieving alert information from user feeds, disruption maps, and specific targets. Supports filtering by collections, dates, priorities, geographic regions, target identifiers, and oth
  name: Prewave Alerts API
  slug: prewave-alerts-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Public API for managing collections in Prewave's supply chain network. Collections are used to organize and group suppliers (targets) in your supply chain.
  name: Prewave Collections - Management API
  slug: prewave-collections-management-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Allows you to retrieve network information. Like tree-graph and commodity-graph.
  name: Prewave Collections - Network API
  slug: prewave-collections-network-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Public API for managing targets within collections in Prewave's supply chain network.
  name: Prewave Collections - Targets API
  slug: prewave-collections-targets-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Public API for retrieving supplier relationship graphs from tier-n enabled collections.
  name: Prewave Collections - Tier-N API
  slug: prewave-collections-tier-n-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Endpoints for retrieving alerts from the disruption map. Supports filtering by geographic region, collections, countries, and other criteria.
  name: Prewave Disruptions API
  slug: prewave-disruptions-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: 🆕 NEW - Allows you to manage customer Due Diligence Statements (DDS), including creating, updating, submitting, withdrawing customer DDS, and viewing supplier DDS associated with products.
  name: Prewave EUDR - Customers - DDS API
  slug: prewave-eudr-customers-dds-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Allows you to manage customer origin requests for products, including creating, updating, closing requests, and viewing requests per product.
  name: Prewave EUDR - Customers - Origin Requests API
  slug: prewave-eudr-customers-origin-requests-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Allows you to manage customer products, including creating, updating, linking/unlinking products, and deactivating products.
  name: Prewave EUDR - Customers - Products API
  slug: prewave-eudr-customers-products-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Allows you to search for suppliers, find suppliers by IDs or references, and manage supplier connection contacts.
  name: Prewave EUDR - Customers - Suppliers API
  slug: prewave-eudr-customers-suppliers-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Shared reference data for EUDR, including countries, HS codes, and commodities. Available to both customers and suppliers.
  name: Prewave EUDR - Shared API
  slug: prewave-eudr-shared-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Allows suppliers to manage their origin requests, view their customers, and answer origin requests with supplier DDS.
  name: Prewave EUDR - Suppliers API
  slug: prewave-eudr-suppliers-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Get exposure analysis graph and targets
  name: Prewave Exposure API
  slug: prewave-exposure-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Allows you to retrieve information about infotags and groups.
  name: Prewave Infotags API
  slug: prewave-infotags-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Public API for managing enterprise export configurations and retrieving score data in Prewave's supply chain network.
  name: Prewave Scores - Enterprise Export API
  slug: prewave-scores-enterprise-export-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Upload and read custom supplier scores from your systems (e.g. SAP). Bulk upload, list event types, and view history per supplier. Available from June 2026.
  name: Prewave Scores - Externals API
  slug: prewave-scores-externals-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: '⚠️ **DEPRECATED** - Target score endpoints. These endpoints are deprecated and will be removed at the end of December 2026. Use `/public/v1/enterprise-export/scores` instead. **Note**: Responses from '
  name: Prewave Scores - Target API
  slug: prewave-scores-target-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: 🆕 NEW - Supplier connection contact management endpoints. Available from February 2026.
  name: Prewave Suppliers - Connection Contacts API
  slug: prewave-suppliers-connection-contacts-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Supplier management endpoints for listing, retrieving, updating supplier data, and bulk operations.
  name: Prewave Suppliers - Management API
  slug: prewave-suppliers-management-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: 🆕 NEW - Supplier and site management endpoints. Available from January 2026.
  name: Prewave Suppliers - Sites API
  slug: prewave-suppliers-sites-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: Allows you to create or update sites.
  name: Prewave Suppliers - Sites Upsert API
  slug: prewave-suppliers-sites-upsert-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: ⚠️ **DEPRECATED** - This API is deprecated and will be removed at the end of December 2026.
  name: Prewave Suppliers - Supplier Graph API
  slug: prewave-suppliers-supplier-graph-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: 🆕 NEW - API to manage users in the public network. Available from February 2026.
  name: Prewave Users API
  slug: prewave-users-api
- baseURL: https://api.prewave.com
  baseurl_source: declared
  description: 🆕 NEW - API to manage user roles in the public network. Available from February 2026.
  name: Prewave Users - Roles API
  slug: prewave-users-roles-api
arazzos:
- description: Register an outbound product, request commodity origins, attach a DDS, and submit it.
  name: Submit an EUDR Due Diligence Statement
  slug: prewave-eudr-dds-submission
- description: Create a supplier site, run validation and screening, then read its risk alerts.
  name: Onboard and monitor a supplier
  slug: prewave-onboard-and-monitor-supplier
artifact_total: 60
collections:
- collection_type: open
  name: Public Prewave Actions API
  slug: open-prewave-actions-api
- collection_type: open
  name: Public Prewave Actions Alerts API
  slug: open-prewave-alerts-api
- collection_type: open
  name: Public Prewave Actions Collections - Management API
  slug: open-prewave-collections-management-api
- collection_type: open
  name: Public Prewave Actions Collections - Network API
  slug: open-prewave-collections-network-api
- collection_type: open
  name: Public Prewave Actions Collections - Targets API
  slug: open-prewave-collections-targets-api
- collection_type: open
  name: Public Prewave Actions Collections - Tier-N API
  slug: open-prewave-collections-tier-n-api
- collection_type: open
  name: Public Prewave Actions Disruptions API
  slug: open-prewave-disruptions-api
- collection_type: open
  name: Public Prewave Actions EUDR - Customers - DDS API
  slug: open-prewave-eudr-customers-dds-api
- collection_type: open
  name: Public Prewave Actions EUDR - Customers - Origin Requests API
  slug: open-prewave-eudr-customers-origin-requests-api
- collection_type: open
  name: Public Prewave Actions EUDR - Customers - Products API
  slug: open-prewave-eudr-customers-products-api
- collection_type: open
  name: Public Prewave Actions EUDR - Customers - Suppliers API
  slug: open-prewave-eudr-customers-suppliers-api
- collection_type: open
  name: Public Prewave Actions EUDR - Shared API
  slug: open-prewave-eudr-shared-api
- collection_type: open
  name: Public Prewave Actions EUDR - Suppliers API
  slug: open-prewave-eudr-suppliers-api
- collection_type: open
  name: Public Prewave Actions Exposure API
  slug: open-prewave-exposure-api
- collection_type: open
  name: Public Prewave Actions Infotags API
  slug: open-prewave-infotags-api
- collection_type: open
  name: Public Prewave Actions Scores - Enterprise Export API
  slug: open-prewave-scores-enterprise-export-api
- collection_type: open
  name: Public Prewave Actions Scores - Externals API
  slug: open-prewave-scores-externals-api
- collection_type: open
  name: Public Prewave Actions Scores - Target API
  slug: open-prewave-scores-target-api
- collection_type: open
  name: Public Prewave Actions Suppliers - Connection Contacts API
  slug: open-prewave-suppliers-connection-contacts-api
- collection_type: open
  name: Public Prewave Actions Suppliers - Management API
  slug: open-prewave-suppliers-management-api
- collection_type: open
  name: Public Prewave Actions Suppliers - Sites API
  slug: open-prewave-suppliers-sites-api
- collection_type: open
  name: Public Prewave Actions Suppliers - Sites Upsert API
  slug: open-prewave-suppliers-sites-upsert-api
- collection_type: open
  name: Public Prewave Actions Suppliers - Supplier Graph API
  slug: open-prewave-suppliers-supplier-graph-api
- collection_type: open
  name: Public Prewave Actions Users API
  slug: open-prewave-users-api
- collection_type: open
  name: Public Prewave Actions Users - Roles API
  slug: open-prewave-users-roles-api
common:
- group: other
  href: https://artifacts.apis.io/prewave/capabilities/prewave-capability-edges.yml
  title: Prewave Business Capability Map
  type: CapabilityMap
  url: capabilities/prewave-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/prewave/overlays/prewave-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/prewave-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.prewave.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.prewave.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prewave.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.prewave.com
- group: company
  title: ''
  type: Blog
  url: https://www.prewave.com/resources/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prewave.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prewave.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prewave
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prewave.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.prewave.com/
- group: operate
  href: https://artifacts.apis.io/prewave/changelog/prewave-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prewave-changelog.yml
- group: operate
  href: https://artifacts.apis.io/prewave/lifecycle/prewave-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/prewave-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/prewave/lifecycle/prewave-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/prewave-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/prewave/authentication/prewave-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prewave-authentication.yml
- group: design
  href: https://artifacts.apis.io/prewave/conventions/prewave-conventions.yml
  title: ''
  type: Conventions
  url: conventions/prewave-conventions.yml
- group: design
  href: https://artifacts.apis.io/prewave/errors/prewave-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/prewave-error-codes.yml
- group: design
  href: https://artifacts.apis.io/prewave/data-model/prewave-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prewave-data-model.yml
- group: design
  href: https://artifacts.apis.io/prewave/conformance/prewave-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prewave-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prewave/mcp/prewave-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/prewave-mcp.yml
- group: agent
  href: https://artifacts.apis.io/prewave/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prewave/arazzo/prewave-onboard-and-monitor-supplier.yml
  title: Onboard and monitor a supplier
  type: Arazzo
  url: arazzo/prewave-onboard-and-monitor-supplier.yml
- group: design
  href: https://artifacts.apis.io/prewave/arazzo/prewave-eudr-dds-submission.yml
  title: Submit an EUDR Due Diligence Statement
  type: Arazzo
  url: arazzo/prewave-eudr-dds-submission.yml
- group: agent
  href: https://artifacts.apis.io/prewave/llms/prewave-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prewave-llms.txt
- group: agent
  href: https://artifacts.apis.io/prewave/agentic-access/prewave-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prewave-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/prewave/security/prewave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prewave-domain-security.yml
created: '2026-07-17'
description: Prewave is a Vienna-based AI-powered supply-chain risk intelligence platform that monitors millions of risk events across languages and networks to give enterprises proactive resilience, multi-tier supplier transparency, and sustainability-compliance automation (EU Deforestation Regulation, LkSG, and CSDDD). The Public Prewave API is a REST API at api.prewave.com covering suppliers and sites, collections and the Tier-N supplier graph, alerts and the risk feed, disruptions, risk scores (target, external, and enterprise export), exposure graphs, EUDR products / origin requests / Due Diligence Statements, actions, and user and role management. It authenticates with an X-Auth-Token API key.
image: https://www.prewave.com/apple-touch-icon.png
layout: provider
modified: '2026-07-20'
name: Prewave
nav: Providers
network: true
overview: 'Prewave publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Actions API, Alerts API, Collections - Management API, and 22 more. Tagged areas include Company, Software-as-a-Service, Supply Chain, Risk Intelligence, and Sustainability.


  The Prewave catalog on APIs.io includes 1 Spectral governance ruleset.


  Prewave''s developer surface includes documentation, API reference, engineering blog, changelog, authentication, and 22 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Prewave API Rules
  rule_count: 69
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 17
  slug: prewave-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 42.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.54
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 63.7
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 45.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/prewave/prewave-2026-08-17T081335.png
security:
- kind: authentication
  name: Prewave Authentication
  slug: prewave-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Prewave Domain Security
  slug: prewave-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Prewave Trust Center
  slug: prewave-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: File EUDR due-diligence statements
  slug: prewave-eudr-due-diligence
  url: https://artifacts.apis.io/prewave/skills/prewave-eudr-due-diligence.md
- name: Monitor supplier risk alerts and scores
  slug: prewave-monitor-risk
  url: https://artifacts.apis.io/prewave/skills/prewave-monitor-risk.md
- name: Onboard and screen suppliers
  slug: prewave-onboard-suppliers
  url: https://artifacts.apis.io/prewave/skills/prewave-onboard-suppliers.md
slug: prewave
tags:
- Company
- Software-as-a-Service
- Supply Chain
- Risk Intelligence
- Sustainability
- Compliance
- EUDR
- Supplier Management
website: https://www.prewave.com/
---
