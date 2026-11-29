---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    consent_identity: false
    delegated_identity: documented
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
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Propel Software (Propel PLM) Agentic Access
  operation_count: 33
  slug: propelplm-agentic-access
  summary_line: 33 operations · 9 acting
api_count: 10
apis:
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The assets API from Propel Software (Propel PLM) — 1 operation(s) for assets.
  name: Propel Software (Propel PLM) assets API
  slug: propelplm-assets-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The Attachment API from Propel Software (Propel PLM) — 2 operation(s) for attachment.
  name: Propel Software (Propel PLM) Attachment API
  slug: propelplm-attachment-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The Bill of Material API from Propel Software (Propel PLM) — 1 operation(s) for bill of material.
  name: Propel Software (Propel PLM) Bill of Material API
  slug: propelplm-bill-of-material-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The BOM API from Propel Software (Propel PLM) — 2 operation(s) for bom.
  name: Propel Software (Propel PLM) BOM API
  slug: propelplm-bom-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The categories API from Propel Software (Propel PLM) — 3 operation(s) for categories.
  name: Propel Software (Propel PLM) categories API
  slug: propelplm-categories-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The change API from Propel Software (Propel PLM) — 3 operation(s) for change.
  name: Propel Software (Propel PLM) Change API
  slug: propelplm-change-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The channels API from Propel Software (Propel PLM) — 3 operation(s) for channels.
  name: Propel Software (Propel PLM) Channels API
  slug: propelplm-channels-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The Configuration API from Propel Software (Propel PLM) — 1 operation(s) for configuration.
  name: Propel Software (Propel PLM) Configuration API
  slug: propelplm-configuration-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The Item API from Propel Software (Propel PLM) — 2 operation(s) for item.
  name: Propel Software (Propel PLM) Item API
  slug: propelplm-item-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The ManufacturerItem API from Propel Software (Propel PLM) — 1 operation(s) for manufactureritem.
  name: Propel Software (Propel PLM) ManufacturerItem API
  slug: propelplm-manufactureritem-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The ManufacturerPart API from Propel Software (Propel PLM) — 2 operation(s) for manufacturerpart.
  name: Propel Software (Propel PLM) ManufacturerPart API
  slug: propelplm-manufacturerpart-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The markup API from Propel Software (Propel PLM) — 1 operation(s) for markup.
  name: Propel Software (Propel PLM) Markup API
  slug: propelplm-markup-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The products API from Propel Software (Propel PLM) — 5 operation(s) for products.
  name: Propel Software (Propel PLM) Products API
  slug: propelplm-products-api
- baseURL: https://na85.salesforce.com/services/apexrest/PDLM/api
  baseurl_source: declared
  description: The variants API from Propel Software (Propel PLM) — 4 operation(s) for variants.
  name: Propel Software (Propel PLM) Variants API
  slug: propelplm-variants-api
artifact_total: 42
asyncapis:
- description: ''
  name: Propelplm Events
  slug: propelplm-events
collections:
- collection_type: open
  name: Get Bom Assembly API
  slug: open-propelplm-assembly-api
- collection_type: open
  name: Get Bom Assembly assets API
  slug: open-propelplm-assets-api
- collection_type: open
  name: Get Bom Assembly Attachment API
  slug: open-propelplm-attachment-api
- collection_type: open
  name: Get Bom Assembly Bill of Material API
  slug: open-propelplm-bill-of-material-api
- collection_type: open
  name: Get Assembly BOM API
  slug: open-propelplm-bom-api
- collection_type: open
  name: Get Bom Assembly categories API
  slug: open-propelplm-categories-api
- collection_type: open
  name: Get Bom Assembly change API
  slug: open-propelplm-change-api
- collection_type: open
  name: Get Bom Assembly channels API
  slug: open-propelplm-channels-api
- collection_type: open
  name: Get Bom Assembly Configuration API
  slug: open-propelplm-configuration-api
- collection_type: open
  name: Get Bom Assembly Item API
  slug: open-propelplm-item-api
- collection_type: open
  name: Get Bom Assembly ManufacturerItem API
  slug: open-propelplm-manufactureritem-api
- collection_type: open
  name: Get Bom Assembly ManufacturerPart API
  slug: open-propelplm-manufacturerpart-api
- collection_type: open
  name: Get Bom Assembly markup API
  slug: open-propelplm-markup-api
- collection_type: open
  name: Get Bom Assembly products API
  slug: open-propelplm-products-api
- collection_type: open
  name: Get Bom Assembly variants API
  slug: open-propelplm-variants-api
common:
- group: commercial
  href: https://artifacts.apis.io/propelplm/plans/propelplm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/propelplm-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.propelsoftware.com/newsroom
- group: other
  href: https://artifacts.apis.io/propelplm/capabilities/propelplm-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/propelplm-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/propelplm/agentic-access/propelplm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/propelplm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/propelplm/security/propelplm-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/propelplm-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.propelsoftware.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.propelplm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.propelplm.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.propelplm.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.propelplm.com/docs/available-apis/
- group: auth
  href: https://artifacts.apis.io/propelplm/authentication/propelplm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propelplm-authentication.yml
- group: auth
  href: https://artifacts.apis.io/propelplm/scopes/propelplm-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/propelplm-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://converged.propelsoftware.com/
- group: operate
  title: ''
  type: Support
  url: https://propelplm.my.site.com/helpcenter/s/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.propelsoftware.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.propelsoftware.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.propelsoftware.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/propelplm
- group: operate
  title: ''
  type: StatusPage
  url: https://status.propelsoftware.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.propelsoftware.com/trust
- group: build
  title: ''
  type: Postman
  url: https://api-docs.propelplm.com/
- group: build
  href: https://artifacts.apis.io/propelplm/packages/propelplm-packages.yml
  title: ''
  type: Packages
  url: packages/propelplm-packages.yml
- group: agent
  href: https://artifacts.apis.io/propelplm/well-known/propelplm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propelplm-well-known.yml
- group: agent
  href: https://artifacts.apis.io/propelplm/mcp/propelplm-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/propelplm-mcp.yml
- group: agent
  href: https://artifacts.apis.io/propelplm/llms/propelplm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propelplm-llms.txt
- group: other
  href: https://artifacts.apis.io/propelplm/overlays/propelplm-core-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/propelplm-core-overlay.yaml
- group: design
  href: https://artifacts.apis.io/propelplm/conformance/propelplm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/propelplm-conformance.yml
- group: design
  href: https://artifacts.apis.io/propelplm/errors/propelplm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/propelplm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/propelplm/lifecycle/propelplm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/propelplm-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/propelplm/security/propelplm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propelplm-domain-security.yml
- group: design
  href: https://artifacts.apis.io/propelplm/conventions/propelplm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/propelplm-conventions.yml
- group: design
  href: https://artifacts.apis.io/propelplm/data-model/propelplm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/propelplm-data-model.yml
- group: operate
  href: https://artifacts.apis.io/propelplm/changelog/propelplm-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/propelplm-changelog.yml
- group: design
  href: https://artifacts.apis.io/propelplm/asyncapi/propelplm-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/propelplm-events.yml
- group: start
  href: https://artifacts.apis.io/propelplm/sandbox/propelplm-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/propelplm-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/propelplm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/propelplm/terms/propelplm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/propelplm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/propelplm/privacy/propelplm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/propelplm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/propelplm/compliance/propelplm-compliance.yml
  title: ''
  type: Attestations
  url: compliance/propelplm-compliance.yml
- group: other
  href: https://artifacts.apis.io/propelplm/eligibility/propelplm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/propelplm-eligibility.yml
created: '2026-07-17'
description: Propel Software is an AI-powered product data platform for manufacturers and product companies, unifying Product Lifecycle Management (PLM), Quality Management (QMS), and Product Information Management (PIM) on a single system of record built natively on the Salesforce Platform. Propel exposes a resource-based REST API (Salesforce Apex REST) for the core PLM objects — Items, Bills of Material, Changes/ECOs, and Attachments — plus a bulk Import API and a read-oriented PIM API for syndicating product, variant, category, channel, and digital-asset data to commerce and marketing channels. All API access is authenticated with Salesforce OAuth 2.0 bearer tokens and executes within the requesting user's permission scope. Propel is backed by Norwest Venture Partners.
finops:
- has_sources: true
  method: derived
  name: Propel Software (Propel PLM) Finops
  primary_unit: annual license fees
  service_category: ''
  slug: propelplm-finops
  template: false
image: https://www.propelsoftware.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: Propel Software (Propel PLM)
nav: Providers
network: true
overview: 'Propel Software (Propel PLM) publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including assets API, Attachment API, Bill of Material API, and 11 more. Tagged areas include Company, PLM, Quality Management, Product Information Management, and Manufacturing.


  The Propel Software (Propel PLM) catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Propel Software (Propel PLM)''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, support, pricing, and 33 more developer resources.'
plans:
- name: Propel Software (Propel PLM) Plans Pricing
  plan_count: 3
  slug: propelplm-plans-pricing
- name: Propel Software (Propel PLM) Price Estimates
  plan_count: 0
  slug: propelplm-price-estimates
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Propel Software (Propel PLM) API Rules
  rule_count: 55
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 6
  slug: propelplm-rules
scopes:
- name: Propel Software (Propel PLM) Scopes
  scope_count: 4
  slug: propelplm-scopes
  summary_line: 4 scopes · implicit/authorizationCode
score:
  band: exemplar
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.47
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 56.4
    developer_ergonomics: 70.8
    discoverability: 78.6
    operational_transparency: 40.5
  previous_composite: 66.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 33.3
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: fedramp
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/propelplm/propelplm-2026-08-17T081348.png
security:
- kind: authentication
  name: Propel Software (Propel PLM) Authentication
  slug: propelplm-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Propel Software (Propel PLM) Domain Security
  slug: propelplm-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Propel Software (Propel PLM) Trust Center
  slug: propelplm-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
skill_count: 3
skills:
- name: Create a Propel Item and build its BOM
  slug: propelplm-create-item-and-bom
- name: Create and release a Propel Change (ECO)
  slug: propelplm-manage-change-order
- name: Sync a product catalog from Propel PIM
  slug: propelplm-sync-pim-catalog
slug: propelplm
tags:
- Company
- PLM
- Quality Management
- Product Information Management
- Manufacturing
- Salesforce
- Bill of Materials
- Change Management
website: https://www.propelsoftware.com
---
