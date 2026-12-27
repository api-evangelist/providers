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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 384
  human_in_the_loop: 0
  name: Microsoft OneNote Agentic Access
  operation_count: 812
  slug: microsoft-onenote-agentic-access
  summary_line: 812 operations · 384 acting
api_count: 2
apis:
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The groups.site API from Microsoft OneNote — 104 operation(s) for groups.site.
  name: Microsoft OneNote Groups.site API
  slug: microsoft-onenote-groups-site-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The me.onenote API from Microsoft OneNote — 103 operation(s) for me.onenote.
  name: Microsoft OneNote Me.onenote API
  slug: microsoft-onenote-me-onenote-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The Notebooks API from Microsoft OneNote, for notebooks.
  name: Microsoft OneNote Notebooks API
  phrasing_intents:
  - id: listNotebooks
    intent: List my OneNote notebooks
    question: Which OneNote notebooks do I have?
  - id: createNotebook
    intent: Create a OneNote notebook
    question: How do I create a new notebook in OneNote?
  - id: getNotebook
    intent: Get a OneNote notebook
    question: How do I open a specific notebook in OneNote?
  phrasing_ops: 3
  slug: microsoft-onenote-notebooks-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The Pages API from Microsoft OneNote, for pages.
  name: Microsoft OneNote Pages API
  phrasing_intents:
  - id: listSectionPages
    intent: List pages in a section
    question: Which pages are in a particular section of my OneNote notebook?
  - id: createSectionPage
    intent: Create a page in a section
    question: How do I add a new page to a section?
  - id: listPages
    intent: List my OneNote pages
    question: What pages do I have across all my notebooks?
  - id: getPage
    intent: Get a page's metadata
    question: What are the metadata details of a page?
  - id: deletePage
    intent: Delete a page
    question: How do I delete a page from my notebook?
  - id: getPageContent
    intent: Get a page's HTML content
    question: How do I read the actual text and markup of a page?
  - id: updatePageContent
    intent: Update a page's content
    question: How do I edit the text of an existing page?
  phrasing_ops: 7
  slug: microsoft-onenote-pages-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The SectionGroups API from Microsoft OneNote, for sectiongroups.
  name: Microsoft OneNote Section Groups API
  phrasing_intents:
  - id: listNotebookSectionGroups
    intent: List section groups in a notebook
    question: What section groups are in a particular notebook?
  - id: createNotebookSectionGroup
    intent: Create a section group in a notebook
    question: How do I create a new section group inside a notebook?
  - id: listSectionGroups
    intent: List section groups across the account
    question: Which section groups exist across my whole account?
  phrasing_ops: 3
  slug: microsoft-onenote-sectiongroups-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: The Sections API from Microsoft OneNote, for sections.
  name: Microsoft OneNote Sections API
  phrasing_intents:
  - id: listNotebookSections
    intent: List sections in a notebook
    question: What sections are in a particular notebook?
  - id: createNotebookSection
    intent: Create a section in a notebook
    question: How do I add a new section to a notebook?
  - id: listSections
    intent: List my OneNote sections
    question: Which sections do I have in OneNote?
  - id: getSection
    intent: Get a section
    question: How do I read the details of one section?
  phrasing_ops: 4
  slug: microsoft-onenote-sections-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The groups.onenote API from Microsoft OneNote, for groups.onenote.
  name: Microsoft OneNote Groups.onenote API
  slug: microsoft-onenote-groups-onenote-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The sites.onenote API from Microsoft OneNote, for sites.onenote.
  name: Microsoft OneNote Sites.onenote API
  slug: microsoft-onenote-sites-onenote-api
- baseURL: https://graph.microsoft.com/v1.0/
  baseurl_source: declared
  description: The users.onenote API from Microsoft OneNote, for users.onenote.
  name: Microsoft OneNote Users.onenote API
  slug: microsoft-onenote-users-onenote-api
artifact_total: 35
collections:
- collection_type: open
  name: Microsoft OneNote API (Microsoft Graph) Notebooks API
  slug: open-microsoft-onenote-notebooks-api
- collection_type: open
  name: Microsoft OneNote API (Microsoft Graph) Notebooks Pages API
  slug: open-microsoft-onenote-pages-api
- collection_type: open
  name: Microsoft OneNote API (Microsoft Graph) Notebooks SectionGroups API
  slug: open-microsoft-onenote-sectiongroups-api
- collection_type: open
  name: Microsoft OneNote API (Microsoft Graph) Notebooks Sections API
  slug: open-microsoft-onenote-sections-api
- collection_type: open
  name: Microsoft OneNote API (Microsoft Graph)
  slug: open-microsoft-onenote
common:
- group: agent
  href: https://artifacts.apis.io/microsoft-onenote/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-onenote/security/microsoft-onenote-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-onenote-vulnerability-disclosure.yml
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: design
  href: https://artifacts.apis.io/microsoft-onenote/conventions/microsoft-onenote-conventions.yml
  title: ''
  type: Conventions
  url: conventions/microsoft-onenote-conventions.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-onenote/rate-limits/microsoft-onenote-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-onenote-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/microsoft-onenote/rules/microsoft-onenote-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-onenote-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft-onenote/json-ld/microsoft-onenote-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-onenote-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft-onenote/vocabulary/microsoft-onenote-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-onenote-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microsoft-onenote/data-model/microsoft-onenote-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-onenote-data-model.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/graph/versioning-and-support
- group: design
  href: https://artifacts.apis.io/microsoft-onenote/lifecycle/microsoft-onenote-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-onenote-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/microsoft-onenote/errors/microsoft-onenote-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-onenote-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft-onenote/conformance/microsoft-onenote-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-onenote-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-onenote/llms/microsoft-onenote-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-onenote-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft-onenote/well-known/microsoft-onenote-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-onenote-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft-onenote/well-known/microsoft-onenote-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-onenote-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft-onenote/hosts/microsoft-onenote-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-onenote-hosts.yml
- group: build
  href: https://artifacts.apis.io/microsoft-onenote/integrations/microsoft-onenote-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-onenote-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/microsoft-onenote/vendors/microsoft-onenote-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-onenote-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft-onenote/packages/microsoft-onenote-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-onenote-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: company
  title: ''
  type: Blog
  url: https://devblogs.microsoft.com/microsoft365dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/graph/onenote-create-page
- group: auth
  href: https://artifacts.apis.io/microsoft-onenote/scopes/microsoft-onenote-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-onenote-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-onenote/plans/microsoft-onenote-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-onenote-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-onenote/finops/microsoft-onenote-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-onenote-finops.yml
- group: agent
  href: https://artifacts.apis.io/microsoft-onenote/agentic-access/microsoft-onenote-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-onenote-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-onenote/security/microsoft-onenote-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-onenote-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft-onenote/authentication/microsoft-onenote-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-onenote-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/microsoftgraph
- group: start
  title: ''
  type: Portal
  url: https://portal.azure.com/
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/en-us/microsoft-365/onenote/digital-note-taking-app
- group: docs
  title: ''
  type: Documentation
  url: https://learn.microsoft.com/en-us/graph/integrate-with-onenote
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/graph/auth/
- group: build
  title: ''
  type: SDKs
  url: https://learn.microsoft.com/en-us/graph/sdks/sdks-overview
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/graph/changelog
- group: operate
  title: ''
  type: RateLimits
  url: https://learn.microsoft.com/en-us/graph/throttling
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/en-us/privacystatement
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: commercial
  href: https://artifacts.apis.io/microsoft-onenote/terms/microsoft-onenote-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-onenote-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft-onenote/privacy/microsoft-onenote-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microsoft-onenote-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/microsoft-onenote/deprecation/microsoft-onenote-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/microsoft-onenote-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/microsoft-onenote/eligibility/microsoft-onenote-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-onenote-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft-onenote/ai-preferences/microsoft-onenote-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-onenote-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft-onenote/data-license/microsoft-onenote-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-onenote-data-license.yml
created: '2024-01-01'
description: Microsoft OneNote is a digital note-taking application. It provides API access through Microsoft Graph for managing notebooks, sections, section groups, and pages stored in OneDrive or SharePoint.
finops:
- has_sources: false
  method: generated
  name: Microsoft OneNote Finops
  primary_unit: request
  service_category: API
  slug: microsoft-onenote-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/microsoft-onenote.png
json_schemas:
- name: GenericList
  property_count: 1
  slug: microsoft-onenote-generic-list
- name: GenericObject
  property_count: 0
  slug: microsoft-onenote-generic-object
- name: CopyNotebookModel
  property_count: 15
  slug: microsoft-onenote-microsoft-graph-copy-notebook-model
- name: microsoft.graph.notebook
  property_count: 15
  slug: microsoft-onenote-microsoft-graph-notebook
- name: microsoft.graph.onenotePage
  property_count: 14
  slug: microsoft-onenote-microsoft-graph-onenote-page
- name: microsoft.graph.onenote
  property_count: 7
  slug: microsoft-onenote-microsoft-graph-onenote
- name: microsoft.graph.onenoteSection
  property_count: 13
  slug: microsoft-onenote-microsoft-graph-onenote-section
- name: microsoft.graph.sectionGroup
  property_count: 13
  slug: microsoft-onenote-microsoft-graph-section-group
jsonld:
- class_count: 29
  name: Microsoft Onenote Context
  property_count: 36
  slug: microsoft-onenote-context
layout: provider
modified: '2026-05-19'
name: Microsoft OneNote
nav: Providers
network: true
overview: 'Microsoft OneNote publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Groups.site API, Me.onenote API, Notebooks API, and 6 more. Tagged areas include Microsoft, Microsoft 365, Notebooks, Notes, and Productivity.


  The Microsoft OneNote catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Microsoft OneNote''s developer surface includes engineering blog, getting-started guide, authentication, developer portal, documentation, changelog, support, and 40 more developer resources.'
plans:
- name: Microsoft OneNote Plans Pricing
  plan_count: 3
  slug: microsoft-onenote-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 6
  name: Microsoft OneNote Rate Limits
  slug: microsoft-onenote-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Microsoft OneNote API Rules
  rule_count: 44
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 5
  slug: microsoft-onenote-rules
scopes:
- name: Microsoft OneNote Scopes
  scope_count: 6
  slug: microsoft-onenote-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 59.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.02
  coverage:
    artifact_dirs: 40
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 63.8
    developer_ergonomics: 64.5
    discoverability: 76.8
    operational_transparency: 69.0
  previous_composite: 59.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microsoft-onenote/microsoft-onenote-2026-06-20T185517.png
security:
- kind: authentication
  name: Microsoft OneNote Authentication
  slug: microsoft-onenote-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Microsoft OneNote Domain Security
  slug: microsoft-onenote-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft OneNote Vulnerability Disclosure
  slug: microsoft-onenote-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: microsoft-onenote-capture-note
  slug: microsoft-onenote-capture-note
  url: https://artifacts.apis.io/microsoft-onenote/skills/microsoft-onenote-capture-note.md
- name: microsoft-onenote-organize-notebooks
  slug: microsoft-onenote-organize-notebooks
  url: https://artifacts.apis.io/microsoft-onenote/skills/microsoft-onenote-organize-notebooks.md
- name: microsoft-onenote-update-page
  slug: microsoft-onenote-update-page
  url: https://artifacts.apis.io/microsoft-onenote/skills/microsoft-onenote-update-page.md
slug: microsoft-onenote
tags:
- Microsoft
- Microsoft 365
- Notebooks
- Notes
- Productivity
website: https://www.microsoft.com/en-us/microsoft-365/onenote/digital-note-taking-app
---
