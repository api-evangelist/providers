---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Brandfolder Agentic Access
  operation_count: 73
  slug: brandfolder-agentic-access
  summary_line: 73 operations · 38 acting
api_count: 1
apis:
- baseURL: https://brandfolder.com/api/v4
  baseurl_source: declared
  description: Assets are the core resource of Brandfolder. They act like containers that hold all of your digital resources and files, which we call Attachments. They belong to a Section in a Brandfolder and can al
  name: Brandfolder Assets API
  slug: brandfolder-assets-api
- baseURL: https://brandfolder.com/api/v4
  baseurl_source: declared
  description: Attachments are the representation of digital assets in Brandfolder. Generally speaking, they are actual files but can also be colors, fonts, links to embedded/external media, etc. They belong to an A
  name: Brandfolder Attachments API
  slug: brandfolder-attachments-api
- baseURL: https://brandfolder.com/api/v4
  baseurl_source: declared
  description: 'Brandfolder''s Binary Upload service allows for authenticated users to upload locally stored files into Brandfolder via our API. Binary Upload is a multi-step process: 1. [Get an upload URL](/api/brand'
  name: Brandfolder Binary Upload API
  slug: brandfolder-binary-upload-api
- baseURL: https://brandfolder.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Brandfolders are nested directly underneath an Organization in the overall heirarchy. They can have many Collections, Sections, and Assets.
  name: Brandfolder Brandfolders API
  slug: brandfolder-brandfolders-api
- baseURL: https://brandfolder.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: Collections are nested under a Brandfolder and contain many Assets. They are mainly used as an additional way to organize, manage, share, and restrict access to a subset of Assets within your Brandfol
  name: Brandfolder Collections API
  slug: brandfolder-collections-api
- baseURL: https://brandfolder.com/api/v4
  baseurl_source: declared
  description: Custom Fields can be assigned to Assets and are generally helpful for organizing and searching Assets within a Brandfolder, as well as for understanding more details about each Asset. Each Custom Fiel
  name: Brandfolder Custom Fields API
  slug: brandfolder-custom-fields-api
- baseURL: https://brandfolder.com/api/v4
  baseurl_source: declared
  description: Invitations are exactly what they sound like and can be created to invite Users to join your Organization, Brandfolder, or Collection as a `guest`, `collaborator`, `admin`, or (when inviting someone t
  name: Brandfolder Invitations API
  slug: brandfolder-invitations-api
- baseURL: https://brandfolder.com/api/v4
  baseurl_source: declared
  description: Brandfolder's Labels are an enhanced organization and findability feature meant to provide the peace of mind that comes with an organization's existing folder structure. Think of Labels like your musi
  name: Brandfolder Labels API
  slug: brandfolder-labels-api
- baseURL: https://brandfolder.com/api/v4
  baseurl_source: declared
  conformant_ops: 0
  description: An Organization is the top level resource of all objects in Brandfolder. It can have many Brandfolders nested beneath it.
  name: Brandfolder Organizations API
  slug: brandfolder-organizations-api
- baseURL: https://brandfolder.com/api/v4
  baseurl_source: declared
  description: 'Sections are nested under a Brandfolder and contain many Assets. They exist to help keep Assets organized within a Brandfolder. They also determine which type of digital assets can be uploaded within '
  name: Brandfolder Sections API
  slug: brandfolder-sections-api
- baseURL: https://brandfolder.com/api/v4
  baseurl_source: declared
  description: 'Tags can be assigned to Assets and are generally helpful for organizing and searching Assets within a Brandfolder. Each Tag is essentially a keyword associated with exactly one Asset. For example, if '
  name: Brandfolder Tags API
  slug: brandfolder-tags-api
- baseURL: https://brandfolder.com/api/v4
  baseurl_source: declared
  description: User permissions describe relationships between Organizations, Brandfolders, Collections, Portals or Brandguides and the users that have access to them. Learn more about permissioning in our Knowledge
  name: Brandfolder User Permissions API
  slug: brandfolder-user-permissions-api
- baseURL: https://brandfolder.com/api/v4
  baseurl_source: declared
  description: The Brandfolder Webhooks service allows you to subscribe to event-based notifications (callbacks) when a qualifying event is triggered within Brandfolder. Asset data will then be sent to the user-prov
  name: Brandfolder Webhooks API
  slug: brandfolder-webhooks-api
artifact_total: 30
asyncapis:
- description: ''
  name: Brandfolder Webhooks
  slug: brandfolder-webhooks
common:
- group: other
  href: https://artifacts.apis.io/brandfolder/capabilities/brandfolder-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/brandfolder-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/brandfolder/overlays/brandfolder-openapi-original-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brandfolder-openapi-original-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/brandfolder/mcp/brandfolder-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/brandfolder-mcp.yml
- group: agent
  href: https://artifacts.apis.io/brandfolder/agentic-access/brandfolder-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brandfolder-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/brandfolder/authentication/brandfolder-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brandfolder-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brandfolder/security/brandfolder-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/brandfolder-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/brandfolder/security/brandfolder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brandfolder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brandfolder.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.smartsheet.com/api/brandfolder
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brandfolder
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brandfolder-inc-
- group: company
  title: ''
  type: Blog
  url: https://brandfolder.engineering/
- group: commercial
  title: ''
  type: Pricing
  url: https://brandfolder.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.brandfolder.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/Brandfolder
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.smartsheet.com/api/brandfolder
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.smartsheet.com/api/brandfolder/introduction
- group: operate
  title: ''
  type: Support
  url: https://help.smartsheet.com/brandfolder
- group: operate
  title: ''
  type: Community
  url: https://community.smartsheet.com/
- group: start
  title: ''
  type: Login
  url: https://brandfolder.com/signin/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.smartsheet.com/legal/user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.smartsheet.com/legal/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.smartsheet.com/legal/bugbounty
- group: auth
  href: https://artifacts.apis.io/brandfolder/security/brandfolder-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brandfolder-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.smartsheet.com/legal/security
- group: design
  href: https://artifacts.apis.io/brandfolder/conformance/brandfolder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brandfolder-conformance.yml
- group: build
  href: https://artifacts.apis.io/brandfolder/packages/brandfolder-packages.yml
  title: ''
  type: Packages
  url: packages/brandfolder-packages.yml
- group: build
  href: https://artifacts.apis.io/brandfolder/packages/brandfolder-packages.yml
  title: ''
  type: SDKs
  url: packages/brandfolder-packages.yml
- group: design
  href: https://artifacts.apis.io/brandfolder/components/brandfolder-components.yml
  title: ''
  type: Components
  url: components/brandfolder-components.yml
- group: design
  href: https://artifacts.apis.io/brandfolder/conventions/brandfolder-conventions.yml
  title: ''
  type: Conventions
  url: conventions/brandfolder-conventions.yml
- group: design
  href: https://artifacts.apis.io/brandfolder/lifecycle/brandfolder-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brandfolder-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/brandfolder/changelog/brandfolder-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/brandfolder-changelog.yml
- group: agent
  href: https://artifacts.apis.io/brandfolder/llms/brandfolder-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brandfolder-llms.txt
- group: agent
  href: https://artifacts.apis.io/brandfolder/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/brandfolder/plans/brandfolder-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brandfolder-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brandfolder/rate-limits/brandfolder-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brandfolder-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brandfolder/finops/brandfolder-finops.yml
  title: ''
  type: FinOps
  url: finops/brandfolder-finops.yml
created: 2026-06-13
description: Brandfolder is a digital asset management (DAM) platform and Smartsheet company that provides a RESTful API for managing brand assets, collections, sections, tags, share links, webhooks, and asset distribution permissions. The API enables organizations to push Brandfolder content to other applications, pull data from external sources, and synchronize Brandfolder with other platforms.
finops:
- has_sources: true
  method: derived
  name: Brandfolder Finops
  primary_unit: ''
  service_category: ''
  slug: brandfolder-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brandfolder.png
jsonld:
- class_count: 0
  name: Brandfolder Context
  property_count: 13
  slug: brandfolder-context
layout: provider
mcp_servers:
- description: Remote MCP server at developers.smartsheet.com over HTTP; 6 tools listed.
  name: Brandfolder MCP Server
  slug: smartsheet-developer-portal-docs-mcp
modified: '2026-08-13'
name: Brandfolder
nav: Providers
network: true
overview: 'Brandfolder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Assets API, Attachments API, Binary Upload API, and 10 more. Tagged areas include Digital Asset Management, Brand Management, Assets, Media, and Collection.


  The Brandfolder catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Brandfolder''s developer surface includes authentication, documentation, engineering blog, pricing, getting-started guide, support, changelog, and 30 more developer resources.'
plans:
- name: Brandfolder Plans Pricing
  plan_count: 2
  slug: brandfolder-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Brandfolder Rate Limits
  slug: brandfolder-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Brandfolder API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 5
  slug: brandfolder-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.39
  coverage:
    artifact_dirs: 35
    catalog_earned: 57.5
    catalog_earned_first_party: 8.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 60.8
    developer_ergonomics: 47.0
    discoverability: 75.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 55.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/brandfolder/brandfolder-2026-06-20T173633.png
security:
- kind: authentication
  name: Brandfolder Authentication
  slug: brandfolder-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Brandfolder Domain Security
  slug: brandfolder-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Brandfolder Vulnerability Disclosure
  slug: brandfolder-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Brandfolder Trust Center
  slug: brandfolder-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 5
skills:
- name: Find assets in Brandfolder
  slug: brandfolder-find-assets
- name: Grant and audit Brandfolder access
  slug: brandfolder-manage-access
- name: Subscribe to Brandfolder asset events
  slug: brandfolder-subscribe-to-asset-events
- name: Tag and classify Brandfolder assets
  slug: brandfolder-tag-and-classify
- name: Upload a file into Brandfolder
  slug: brandfolder-upload-asset
slug: brandfolder
tags:
- Digital Asset Management
- Brand Management
- Assets
- Media
- Collection
- Smartsheet
website: https://brandfolder.com
---
