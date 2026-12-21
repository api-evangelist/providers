---
access_model:
  confidence: high
  label: Public docs and specs, approval-gated keys
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - documentation
  - authentication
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 214
  human_in_the_loop: 0
  name: VaultRE Agentic Access
  operation_count: 533
  slug: vaultre-agentic-access
  summary_line: 533 operations · 214 acting
api_count: 4
apis:
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to property and agent advertising
  name: VaultRE Advertising API
  slug: vaultre-advertising-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to AML checks
  name: VaultRE Aml API
  slug: vaultre-aml-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to buildings
  name: VaultRE Buildings API
  slug: vaultre-buildings-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Bulk operations
  name: VaultRE Bulk API
  slug: vaultre-bulk-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to business properties
  name: VaultRE Business Properties API
  slug: vaultre-businessproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to calendar events
  name: VaultRE Calendar API
  slug: vaultre-calendar-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to marketing campaigns
  name: VaultRE Campaigns API
  slug: vaultre-campaigns-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to categories
  name: VaultRE Categories API
  slug: vaultre-categories-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to clearing sales properties
  name: VaultRE Clearing Sales Properties API
  slug: vaultre-clearingsalesproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to commercial properties
  name: VaultRE Commercial Properties API
  slug: vaultre-commercialproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to conjunctional property deals
  name: VaultRE Conjunctionals API
  slug: vaultre-conjunctionals-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to contacts
  name: VaultRE Contacts API
  slug: vaultre-contacts-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to CoreLogic
  name: VaultRE Corelogic API
  slug: vaultre-corelogic-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to commercial deals
  name: VaultRE Deals API
  slug: vaultre-deals-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to email
  name: VaultRE Email API
  slug: vaultre-email-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to listing enquiries
  name: VaultRE Enquiries API
  slug: vaultre-enquiries-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to the event stream
  name: VaultRE Event Stream API
  slug: vaultre-eventstream-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to property feedback
  name: VaultRE Feedback API
  slug: vaultre-feedback-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to FMS leads
  name: VaultRE Fmsleads API
  slug: vaultre-fmsleads-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to holiday rental properties
  name: VaultRE Holiday Rental Properties API
  slug: vaultre-holidayrentalproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to inspections
  name: VaultRE Inspections API
  slug: vaultre-inspections-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Special endpoints for access by integrating partners
  name: VaultRE Integrator API
  slug: vaultre-integrator-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to invoices
  name: VaultRE Invoices API
  slug: vaultre-invoices-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to property keys
  name: VaultRE Keys API
  slug: vaultre-keys-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to land properties
  name: VaultRE Land Properties API
  slug: vaultre-landproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to distribution lists
  name: VaultRE Lists API
  slug: vaultre-lists-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to livestock properties
  name: VaultRE Livestock Properties API
  slug: vaultre-livestockproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to maintenance jobs
  name: VaultRE Maintenance API
  slug: vaultre-maintenance-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to merge fields for SMS and email templates
  name: VaultRE Merge Fields API
  slug: vaultre-mergefields-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to franchise and user messages
  name: VaultRE Messages API
  slug: vaultre-messages-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to open homes
  name: VaultRE Openhomes API
  slug: vaultre-openhomes-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to precincts
  name: VaultRE Precincts API
  slug: vaultre-precincts-api
- baseURL: https://aggregator.api.vaultre.com.au/api/v1.0
  baseurl_source: contract
  description: Operations related to properties
  name: VaultRE Properties API
  slug: vaultre-properties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to property offers
  name: VaultRE Property Offer API
  slug: vaultre-propertyoffer-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to property offer conditions
  name: VaultRE Property Offer Conditions API
  slug: vaultre-propertyofferconditions-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to property portal stats
  name: VaultRE Property Stats API
  slug: vaultre-propertystats-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.3
  baseurl_source: declared
  description: Operations related to REINZ
  name: VaultRE Reinz API
  slug: vaultre-reinz-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to residential properties
  name: VaultRE Residential Properties API
  slug: vaultre-residentialproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to rural properties
  name: VaultRE Rural Properties API
  slug: vaultre-ruralproperties-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to performing searches
  name: VaultRE Search API
  slug: vaultre-search-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to SMS
  name: VaultRE Sms API
  slug: vaultre-sms-api
- baseURL: https://aggregator.api.vaultre.com.au/api/v1.0
  baseurl_source: contract
  description: Operations related to staff
  name: VaultRE Staff API
  slug: vaultre-staff-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to suburbs
  name: VaultRE Suburbs API
  slug: vaultre-suburbs-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to suggest services
  name: VaultRE Suggest API
  slug: vaultre-suggest-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: Operations related to creditors / suppliers
  name: VaultRE Suppliers API
  slug: vaultre-suppliers-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to tasks
  name: VaultRE Tasks API
  slug: vaultre-tasks-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to SMS and email templates
  name: VaultRE Templates API
  slug: vaultre-templates-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.2
  baseurl_source: contract
  description: The tenancies API from VaultRE — 1 operation(s) for tenancies.
  name: VaultRE Tenancies API
  slug: vaultre-tenancies-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to various VaultRE object types
  name: VaultRE Types API
  slug: vaultre-types-api
- baseURL: https://ap-southeast-2.api.vaultre.com.au/api/v1.1
  baseurl_source: contract
  description: Operations related to users
  name: VaultRE User API
  slug: vaultre-user-api
artifact_total: 67
asyncapis:
- description: ''
  name: Vaultre Webhooks
  slug: vaultre-webhooks
collections:
- collection_type: open
  name: VaultRE Aggregator
  slug: open-vaultre-aggregator-api-v1-0
- collection_type: open
  name: VaultRE
  slug: open-vaultre-api-v1-1
- collection_type: open
  name: VaultRE
  slug: open-vaultre-api-v1-2
- collection_type: open
  name: VaultRE
  slug: open-vaultre-api-v1-3
common:
- group: commercial
  href: https://artifacts.apis.io/vaultre/plans/vaultre-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vaultre-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/vaultre/capabilities/vaultre-capability-edges.yml
  title: VaultRE Business Capability Map
  type: CapabilityMap
  url: capabilities/vaultre-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/vaultre/overlays/vaultre-api-v1-3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vaultre-api-v1-3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/vaultre/overlays/vaultre-api-v1-2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vaultre-api-v1-2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/vaultre/overlays/vaultre-api-v1-1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vaultre-api-v1-1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/vaultre/overlays/vaultre-aggregator-api-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vaultre-aggregator-api-v1-0-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/vaultre/agentic-access/vaultre-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vaultre-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vaultre/security/vaultre-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaultre-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vaultre/authentication/vaultre-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vaultre-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.mrisoftware.com/au/products/vault/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.api.vaultre.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.vaultre.com.au/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api.vaultre.com.au/swagger/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.api.vaultre.com.au/basics.html
- group: auth
  title: ''
  type: Authentication
  url: https://docs.api.vaultre.com.au/oauth.html
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.api.vaultre.com.au/guide.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.api.vaultre.com.au/changelog.html
- group: build
  title: ''
  type: CodeExamples
  url: https://docs.api.vaultre.com.au/samples.html
- group: start
  title: ''
  type: SignUp
  url: https://www.mrisoftware.com/au/products/vault/api-integrations/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VaultGroup
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/VaultGroup/api-samples
- group: start
  title: ''
  type: Login
  url: https://login.vaultre.com.au/
- group: operate
  title: ''
  type: Support
  url: https://docs.api.vaultre.com.au/guide.html#assistance
- group: company
  title: ''
  type: Blog
  url: https://www.mrisoftware.com/au/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mrisoftware.com/au/products/vault/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mrisoftware.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mrisoftware.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mrisoftware.com/
- group: design
  href: https://artifacts.apis.io/vaultre/lifecycle/vaultre-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vaultre-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/vaultre/changelog/vaultre-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vaultre-changelog.yml
- group: design
  href: https://artifacts.apis.io/vaultre/conventions/vaultre-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vaultre-conventions.yml
- group: design
  href: https://artifacts.apis.io/vaultre/errors/vaultre-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vaultre-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vaultre/conformance/vaultre-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vaultre-conformance.yml
- group: auth
  href: https://artifacts.apis.io/vaultre/scopes/vaultre-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vaultre-scopes.yml
- group: build
  href: https://artifacts.apis.io/vaultre/packages/vaultre-packages.yml
  title: ''
  type: Packages
  url: packages/vaultre-packages.yml
- group: design
  href: https://artifacts.apis.io/vaultre/data-model/vaultre-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vaultre-data-model.yml
- group: design
  href: https://artifacts.apis.io/vaultre/asyncapi/vaultre-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vaultre-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/vaultre/mcp/vaultre-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/vaultre-mcp.yml
- group: build
  href: https://artifacts.apis.io/vaultre/mcp/vaultre-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/vaultre-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vaultre/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/vaultre/llms/vaultre-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vaultre-llms.txt
created: '2026-07-26'
description: 'VaultRE - now marketed as MRI Vault CRM, after VaultRE''s parent Vault Group / PropTech Group was absorbed into MRI Software - is an Australian cloud real estate CRM and transaction platform used by residential, commercial, rural, land, business and property-management agencies across Australia and New Zealand. It sits in the agency and CRM layer of the value chain rather than the portal or registry layer: it holds the agency''s contacts, appraisals, listings, offers, open homes, feedback, tenancies, maintenance, invoicing and AML records, and feeds listings outward to Australia''s portal duopoly (realestate.com.au and Domain) instead of being a portal, a land registry or a conveyancing rail itself. Unlike most of this sector, VaultRE publishes a genuinely open, versioned, machine-readable contract - a public MkDocs developer site at docs.api.vaultre.com.au carrying downloadable OpenAPI 3.0.1 documents for v1.1, v1.2 and v1.3 of the core API (324 paths and 453 operations in
  v1.3) plus a separate Aggregator API for franchise-group CRM data feeds. The API surface is documented openly but access is not self-serve: anyone can read the docs and download the specs, but API keys are issued only after an integrator-registration request is reviewed and approved (VaultRE states new integrations are generally created within two business days), and each agency must then mint a scoped access token for that integrator from inside its own VaultRE account. RESO plays no part here - Australia has no RESO mandate and no RESO, OData or $metadata reference appears anywhere in VaultRE''s documentation or specifications; the local listing-distribution seam is REAXML and portal-specific feeds instead. Auth is a static X-Api-Key integrator key paired with a per-account Bearer access token, with an OAuth2-style authorisation-code flow available for token minting, scoped tokens readable via GET /scopes, HMAC-SHA512-signed webhooks, and published rate limits of 10 requests per second
  and 10,000 requests per day.'
finops:
- has_sources: true
  method: derived
  name: VaultRE Finops
  primary_unit: ''
  service_category: ''
  slug: vaultre-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vaultre.png
layout: provider
modified: '2026-07-26'
name: VaultRE
nav: Providers
network: true
overview: 'VaultRE publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Advertising API, Aml API, Buildings API, and 47 more. Tagged areas include Real Estate, Australia, New Zealand, PropTech, and CRM.


  The VaultRE catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  VaultRE''s developer surface includes authentication, documentation, API reference, getting-started guide, changelog, code examples, signup flow, and 34 more developer resources.'
plans:
- name: VaultRE Plans Pricing
  plan_count: 0
  slug: vaultre-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: VaultRE API Rules
  rule_count: 62
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 17
  slug: vaultre-rules
scopes:
- name: VaultRE Scopes
  scope_count: 0
  slug: vaultre-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.79
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 64.2
    developer_ergonomics: 57.6
    discoverability: 71.4
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 88.0
      total: 50
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vaultre/vaultre-2026-07-27T125402.png
security:
- kind: authentication
  name: VaultRE Authentication
  slug: vaultre-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: VaultRE Domain Security
  slug: vaultre-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Capture a website enquiry into VaultRE
  slug: vaultre-capture-website-enquiry
- name: Keep a local copy of a VaultRE account in sync
  slug: vaultre-incremental-sync
- name: Onboard agencies as a multi-tenant VaultRE integrator
  slug: vaultre-integrator-onboarding
- name: Run open homes and vendor feedback on a VaultRE listing
  slug: vaultre-listing-campaign-feedback
- name: Publish VaultRE listings on an agency website
  slug: vaultre-website-listing-feed
slug: vaultre
tags:
- Real Estate
- Australia
- New Zealand
- PropTech
- CRM
- Property Listings
- Property Management
- Rentals
- Commercial Real Estate
- Webhook
website: https://www.mrisoftware.com/au/products/vault/
---
