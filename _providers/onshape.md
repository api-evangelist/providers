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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 138
  human_in_the_loop: 1
  name: Onshape Agentic Access
  operation_count: 302
  slug: onshape-agentic-access
  summary_line: 302 operations · 138 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Manage user purchases, subscriptions, and consumables.
  name: Onshape Account API
  slug: onshape-account-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create and manage enterprise aliases. (Enterprise admins only.)
  name: Onshape Alias API
  slug: onshape-alias-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Manage the application-specific metadata that associates application data with Onshape data.
  name: Onshape AppAssociativeData API
  slug: onshape-appassociativedata-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access and modify application elements.
  name: Onshape AppElement API
  slug: onshape-appelement-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create and manage assemblies.
  name: Onshape Assembly API
  slug: onshape-assembly-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Get billing plan data for applications.
  name: Onshape Billing API
  slug: onshape-billing-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create, modify, and translate blob elements.
  name: Onshape BlobElement API
  slug: onshape-blobelement-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create, read, update, and delete comments.
  name: Onshape Comment API
  slug: onshape-comment-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access company information.
  name: Onshape Company API
  slug: onshape-company-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create and manage documents.
  name: Onshape Document API
  slug: onshape-document-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access, create, and translate drawings.
  name: Onshape Drawing API
  slug: onshape-drawing-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access and manage Elements. Every Element in an Onshape document is represented by a tab.
  name: Onshape Element API
  slug: onshape-element-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access valid export rules.
  name: Onshape ExportRule API
  slug: onshape-exportrule-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access and manage Feature Studio Elements.
  name: Onshape FeatureStudio API
  slug: onshape-featurestudio-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access and modify folder sharing permissions.
  name: Onshape Folder API
  slug: onshape-folder-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access the list of things that can be inserted into a document.
  name: Onshape Insertable API
  slug: onshape-insertable-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Manage non-geometric [items](https://cad.onshape.com/help/Content/Plans/items.htm). (Professional, Educator, and Enterprise accounts only.)
  name: Onshape Item API
  slug: onshape-item-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Work with the Onshape Material Library.
  name: Onshape Material API
  slug: onshape-material-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access and modify metadata.
  name: Onshape Metadata API
  slug: onshape-metadata-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access properties associated with metadata categories.
  name: Onshape MetadataCategory API
  slug: onshape-metadatacategory-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Manage the set of valid part numbers.
  name: Onshape NumberingScheme API
  slug: onshape-numberingscheme-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Export Parts and access Part details.
  name: Onshape Part API
  slug: onshape-part-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create valid part numbers.
  name: Onshape PartNumber API
  slug: onshape-partnumber-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access and modify Part Studios.
  name: Onshape PartStudio API
  slug: onshape-partstudio-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create, access, and delete templates for properties tables.
  name: Onshape PropertiesTableTemplate API
  slug: onshape-propertiestabletemplate-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access publication information.
  name: Onshape Publication API
  slug: onshape-publication-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: 'Endpoints for creating , updating, and managing releases. See [API Guide: Release Management](https://onshape-public.github.io/docs/api-adv/relmgmt/).'
  name: Onshape ReleasePackage API
  slug: onshape-releasepackage-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: 'Get revision information. See [API Guide: Release Management](https://onshape-public.github.io/docs/api-adv/relmgmt/)'
  name: Onshape Revision API
  slug: onshape-revision-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access sketch information.
  name: Onshape Sketch API
  slug: onshape-sketch-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Work with Onshape standard content.
  name: Onshape StandardContent API
  slug: onshape-standardcontent-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create, access, and modify Tasks and Action Items.
  name: Onshape Task API
  slug: onshape-task-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access team information.
  name: Onshape Team API
  slug: onshape-team-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access, modify, and delete thumbnails.
  name: Onshape Thumbnail API
  slug: onshape-thumbnail-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Import and export Onshape surfaces, parts, Part Studios, Assemblies, and subassemblies to/from other file formats (STL, PARASOLID, etc).
  name: Onshape Translation API
  slug: onshape-translation-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  conformant_ops: 0
  description: Access user information.
  name: Onshape User API
  slug: onshape-user-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create, modify, and access variables.
  name: Onshape Variables API
  slug: onshape-variables-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Get all versions of the Onshape REST APIs.
  name: Onshape Version API
  slug: onshape-version-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Create and manage [webhooks](https://onshape-public.github.io/docs/app-dev/webhook/).
  name: Onshape Webhook API
  slug: onshape-webhook-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access and modify workflows.
  name: Onshape Workflow API
  slug: onshape-workflow-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Manage application preferences.
  name: Onshape API Application API
  slug: onshape-api-application-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  conformant_ops: 0
  description: Get the OpenAPI specification for the Onshape API.
  name: Onshape Open API
  slug: onshape-open-api-api
- baseURL: https://cad.onshape.com/api/v16
  baseurl_source: declared
  description: Access information on how entities are structured within designs and documents.
  name: Onshape Product structure API
  slug: onshape-product-structure-api
artifact_total: 99
asyncapis:
- description: ''
  name: Onshape Events Webhooks
  slug: onshape-events-webhooks
collections:
- collection_type: open
  name: Onshape REST Account API
  slug: open-onshape-account-api
- collection_type: open
  name: Onshape REST Account Alias API
  slug: open-onshape-alias-api
- collection_type: open
  name: Onshape REST Account APIApplication API
  slug: open-onshape-apiapplication-api
- collection_type: open
  name: Onshape REST Account AppAssociativeData API
  slug: open-onshape-appassociativedata-api
- collection_type: open
  name: Onshape REST Account AppElement API
  slug: open-onshape-appelement-api
- collection_type: open
  name: Onshape REST Account Assembly API
  slug: open-onshape-assembly-api
- collection_type: open
  name: Onshape REST Account Billing API
  slug: open-onshape-billing-api
- collection_type: open
  name: Onshape REST Account BlobElement API
  slug: open-onshape-blobelement-api
- collection_type: open
  name: Onshape REST Account Comment API
  slug: open-onshape-comment-api
- collection_type: open
  name: Onshape REST Account Company API
  slug: open-onshape-company-api
- collection_type: open
  name: Onshape REST Account Document API
  slug: open-onshape-document-api
- collection_type: open
  name: Onshape REST Account Drawing API
  slug: open-onshape-drawing-api
- collection_type: open
  name: Onshape REST Account Element API
  slug: open-onshape-element-api
- collection_type: open
  name: Onshape REST Account ExportRule API
  slug: open-onshape-exportrule-api
- collection_type: open
  name: Onshape REST Account FeatureStudio API
  slug: open-onshape-featurestudio-api
- collection_type: open
  name: Onshape REST Account Folder API
  slug: open-onshape-folder-api
- collection_type: open
  name: Onshape REST Account Insertable API
  slug: open-onshape-insertable-api
- collection_type: open
  name: Onshape REST Account Item API
  slug: open-onshape-item-api
- collection_type: open
  name: Onshape REST Account Material API
  slug: open-onshape-material-api
- collection_type: open
  name: Onshape REST Account Metadata API
  slug: open-onshape-metadata-api
- collection_type: open
  name: Onshape REST Account MetadataCategory API
  slug: open-onshape-metadatacategory-api
- collection_type: open
  name: Onshape REST Account NumberingScheme API
  slug: open-onshape-numberingscheme-api
- collection_type: open
  name: Onshape REST Account OpenApi API
  slug: open-onshape-openapi-api
- collection_type: open
  name: Onshape REST Account Part API
  slug: open-onshape-part-api
- collection_type: open
  name: Onshape REST Account PartNumber API
  slug: open-onshape-partnumber-api
- collection_type: open
  name: Onshape REST Account PartStudio API
  slug: open-onshape-partstudio-api
- collection_type: open
  name: Onshape REST Account ProductStructure API
  slug: open-onshape-productstructure-api
- collection_type: open
  name: Onshape REST Account PropertiesTableTemplate API
  slug: open-onshape-propertiestabletemplate-api
- collection_type: open
  name: Onshape REST Account Publication API
  slug: open-onshape-publication-api
- collection_type: open
  name: Onshape REST Account ReleasePackage API
  slug: open-onshape-releasepackage-api
- collection_type: open
  name: Onshape REST Account Revision API
  slug: open-onshape-revision-api
- collection_type: open
  name: Onshape REST Account Sketch API
  slug: open-onshape-sketch-api
- collection_type: open
  name: Onshape REST Account StandardContent API
  slug: open-onshape-standardcontent-api
- collection_type: open
  name: Onshape REST Account Task API
  slug: open-onshape-task-api
- collection_type: open
  name: Onshape REST Account Team API
  slug: open-onshape-team-api
- collection_type: open
  name: Onshape REST Account Thumbnail API
  slug: open-onshape-thumbnail-api
- collection_type: open
  name: Onshape REST Account Translation API
  slug: open-onshape-translation-api
- collection_type: open
  name: Onshape REST Account User API
  slug: open-onshape-user-api
- collection_type: open
  name: Onshape REST Account Variables API
  slug: open-onshape-variables-api
- collection_type: open
  name: Onshape REST Account Version API
  slug: open-onshape-version-api
- collection_type: open
  name: Onshape REST Account Webhook API
  slug: open-onshape-webhook-api
- collection_type: open
  name: Onshape REST Account Workflow API
  slug: open-onshape-workflow-api
common:
- group: commercial
  href: https://artifacts.apis.io/onshape/plans/onshape-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onshape-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.onshape.com/
- group: other
  href: https://artifacts.apis.io/onshape/capabilities/onshape-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/onshape-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/onshape/security/onshape-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onshape-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/onshape/agentic-access/onshape-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/onshape-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/onshape/scopes/onshape-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/onshape-scopes.yml
- group: auth
  href: https://artifacts.apis.io/onshape/authentication/onshape-authentication.yml
  title: ''
  type: Authentication
  url: authentication/onshape-authentication.yml
- group: build
  href: https://artifacts.apis.io/onshape/packages/onshape-packages.yml
  title: ''
  type: Packages
  url: packages/onshape-packages.yml
- group: build
  href: https://artifacts.apis.io/onshape/packages/onshape-packages.yml
  title: ''
  type: SDKs
  url: packages/onshape-packages.yml
- group: agent
  href: https://artifacts.apis.io/onshape/mcp/onshape-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/onshape-mcp.yml
- group: agent
  href: https://artifacts.apis.io/onshape/llms/onshape-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onshape-llms.txt
- group: other
  href: https://artifacts.apis.io/onshape/overlays/onshape-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/onshape-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/onshape/conformance/onshape-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onshape-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.onshape.com/en/security
- group: design
  href: https://artifacts.apis.io/onshape/errors/onshape-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/onshape-problem-types.yml
- group: design
  href: https://artifacts.apis.io/onshape/lifecycle/onshape-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/onshape-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.onshape.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://onshape-public.github.io/docs/api-versions/
- group: design
  href: https://artifacts.apis.io/onshape/conventions/onshape-conventions.yml
  title: ''
  type: Conventions
  url: conventions/onshape-conventions.yml
- group: design
  href: https://artifacts.apis.io/onshape/data-model/onshape-data-model.yml
  title: ''
  type: DataModel
  url: data-model/onshape-data-model.yml
- group: design
  href: https://artifacts.apis.io/onshape/asyncapi/onshape-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/onshape-events-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/onshape/rate-limits/onshape-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/onshape-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/onshape/changelog/onshape-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/onshape-changelog.yml
- group: agent
  href: https://artifacts.apis.io/onshape/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/onshape/security/onshape-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onshape-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.onshape.com/en/security
- group: auth
  href: https://artifacts.apis.io/onshape/security/onshape-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/onshape-trust-center.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cad.onshape.com/appstore/dev-portal
- group: docs
  title: ''
  type: Documentation
  url: https://onshape-public.github.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://cad.onshape.com/glassworks/explorer/
- group: start
  title: ''
  type: GettingStarted
  url: https://onshape-public.github.io/docs/api-intro/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://onshape-public.github.io/docs/help/
- group: company
  title: ''
  type: Blog
  url: https://www.onshape.com/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onshape-public
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onshape.com/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cad.onshape.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onshape.com/en/legal/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/onshape/terms/onshape-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/onshape-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/onshape/compliance/onshape-compliance.yml
  title: ''
  type: Attestations
  url: compliance/onshape-compliance.yml
- group: other
  href: https://artifacts.apis.io/onshape/eligibility/onshape-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/onshape-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/onshape/ai-preferences/onshape-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/onshape-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/onshape/data-license/onshape-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/onshape-data-license.yml
created: '2026-07-17'
description: Onshape is a cloud-native computer-aided design (CAD) and product data management (PDM) platform, part of PTC, that runs entirely in a web browser with real-time collaboration, versioning, and configurations. Its public REST API (OpenAPI 3.0.1, base https://cad.onshape.com/api/v16) exposes documents, workspaces, versions and microversions, Part Studios, parts, assemblies, drawings, metadata, translations (CAD import/export), release management, and webhooks. Authentication is via OAuth 2.0 or HMAC-signed API keys, with offset/limit pagination and per-endpoint plus annual API call limits. Onshape was surfaced as an a16z portfolio company and enriched with its real developer surface by the API Evangelist pipeline.
finops:
- has_sources: true
  method: derived
  name: Onshape Finops
  primary_unit: user
  service_category: ''
  slug: onshape-finops
  template: false
image: https://github.com/onshape-public.png
layout: provider
modified: '2026-07-20'
name: Onshape
nav: Providers
network: true
overview: 'Onshape publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Account API, Alias API, AppAssociativeData API, and 39 more. Tagged areas include Company, CAD, PLM, Product Data Management, and Engineering.


  The Onshape catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Onshape''s developer surface includes authentication, changelog, documentation, API reference, getting-started guide, support, engineering blog, and 35 more developer resources.'
plans:
- name: Onshape Plans Pricing
  plan_count: 4
  slug: onshape-plans-pricing
- name: Onshape Price Estimates
  plan_count: 0
  slug: onshape-price-estimates
random_paper: 22
rate_limits:
- limit_count: 0
  name: Onshape Rate Limits
  slug: onshape-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Onshape API Rules
  rule_count: 69
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 18
  slug: onshape-rules
scopes:
- name: Onshape Scopes
  scope_count: 24
  slug: onshape-scopes
  summary_line: 24 scopes · authorizationCode
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.92
      facet: regulatory
      mean: 15.1
      score: 41.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.76
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 55.6
    developer_ergonomics: 66.1
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 62.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/onshape/onshape-2026-08-07T190412.png
security:
- kind: authentication
  name: Onshape Authentication
  slug: onshape-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Onshape Domain Security
  slug: onshape-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Onshape Vulnerability Disclosure
  slug: onshape-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Onshape Trust Center
  slug: onshape-trust-center
  summary_line: SOC 2 Type 2
skill_count: 3
skills:
- name: Import and translate a CAD file into Onshape
  slug: onshape-import-and-translate-cad
- name: Create a release package and revision in Onshape
  slug: onshape-release-a-part
- name: Subscribe to Onshape model change webhooks
  slug: onshape-subscribe-to-model-webhooks
slug: onshape
tags:
- Company
- CAD
- PLM
- Product Data Management
- Engineering
- Manufacturing
- Design
- Cloud
- Developer Tools
website: https://www.onshape.com/
---
