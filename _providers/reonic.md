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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 0
  name: Reonic Agentic Access
  operation_count: 111
  slug: reonic-agentic-access
  summary_line: 111 operations · 55 acting
api_count: 1
apis:
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Timeline of events on a project — automatic activity records and manually logged calls and meetings.
  name: Reonic Activities API
  slug: reonic-activities-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Appointments on Reonic-hosted calendars only. External calendars (Google, Microsoft) cannot be read or written through the API.
  name: Reonic Appointments API
  slug: reonic-appointments-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Groupings used to organize [**Calendars**](#tag/calendars).
  name: Reonic Calendar Categories API
  slug: reonic-calendar-categories-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Reonic-hosted calendars only. External calendar integrations (Google, Microsoft) are visible inside the Reonic Portal but are not exposed through the public API.
  name: Reonic Calendars API
  slug: reonic-calendars-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Reusable checklists. Apply one to a residential project to populate its [**Checklists**](#tag/checklists). > [!warning] > **Beta:** These endpoints are in beta and may change as the service evolves. P
  name: Reonic Checklist Templates API
  slug: reonic-checklist-templates-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: The active checklist for a residential project. > [!warning] > **Beta:** These endpoints are in beta and may change as the service evolves. Please report issues or unexpected behavior to our team.
  name: Reonic Checklists API
  slug: reonic-checklists-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Commercial customer projects across the request, offer, and installation lifecycle stages. > [!warning] > **Beta:** These endpoints are in beta and may change as the service evolves. Please report iss
  name: Reonic Commercial Projects API
  slug: reonic-commercial-projects-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Catalog of solar, storage, EV charger, and heat-pump products available to your workspace.
  name: Reonic Components API
  slug: reonic-components-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: External people you interact with, such as customers or leads. Not to be confused with [**Users**](#tag/users), which represent members of your workspace.
  name: Reonic Contacts API
  slug: reonic-contacts-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Folders that organize [**Files**](#tag/files) within a project or contact. > [!note] > Personal and template folders are not exposed via the API.
  name: Reonic File Folders API
  slug: reonic-file-folders-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Files attached to a project or contact. File responses include a download URL valid for 24 hours; refetch the file to obtain a fresh URL after it expires.
  name: Reonic Files API
  slug: reonic-files-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Kanban boards used to group project columns within a lifecycle stage such as request, offer, or installation.
  name: Reonic Kanban Boards API
  slug: reonic-kanban-boards-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Kanban columns projects move through on a [**Kanban Boards**](#tag/kanban-boards).
  name: Reonic Kanban Columns API
  slug: reonic-kanban-columns-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Channels that brought a customer/contact to your workspace, such as referrals, ad campaigns, or partner integrations. Used to attribute projects to their origin.
  name: Reonic Lead Sources API
  slug: reonic-lead-sources-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Resolve a resource into a URL where it can be viewed in the Reonic web app.
  name: Reonic Links API
  slug: reonic-links-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Free-text notes attached to a project or contact.
  name: Reonic Notes API
  slug: reonic-notes-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: 'Pre-configured combinations of planning packages used to quickly populate package categories when creating an offer. > [!warning] > **Beta:** These endpoints are in beta and may change as the service '
  name: Reonic Offer Templates API
  slug: reonic-offer-templates-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: '3D reconstruction jobs built from uploaded site imagery. > [!warning] > **Beta:** These endpoints are in beta and may change as the service evolves. Please report issues or unexpected behavior to our '
  name: Reonic Photogrammetry API
  slug: reonic-photogrammetry-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Standard offer packages for PV, storage, heat pumps, and EV chargers, built from common [**Components**](#tag/components) and service combinations.
  name: Reonic Planning Packages API
  slug: reonic-planning-packages-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Small groups of [**Components**](#tag/components) that can be added to targeted planning sections when a project type or requirement calls for extra components.
  name: Reonic Planning Templates API
  slug: reonic-planning-templates-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Residential customer projects across the request, offer, and installation lifecycle stages.
  name: Reonic Residential Projects API
  slug: reonic-residential-projects-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Requests sent to a customer to sign a residential project's offer. Each carries the offer PDF for every variant the customer can choose between, available even before signing, plus the signed document
  name: Reonic Signature Requests API
  slug: reonic-signature-requests-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Reusable labels for categorizing and filtering projects, contacts, and other entities.
  name: Reonic Tags API
  slug: reonic-tags-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: To-do items attached to a project or contact, with due dates, assignees, and completion state. > [!warning] > **Beta:** These endpoints are in beta and may change as the service evolves. Please report
  name: Reonic Tasks API
  slug: reonic-tasks-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Groups of users. Teams can be assigned to projects and nested under one another.
  name: Reonic Teams API
  slug: reonic-teams-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Time entries logged against projects. > [!warning] > **Beta:** These endpoints are in beta and may change as the service evolves. Please report issues or unexpected behavior to our team.
  name: Reonic Time Tracking API
  slug: reonic-time-tracking-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Two-step uploads for endpoints that accept user-provided file content. Call `POST /uploads/create` to obtain an `uploadUrl` and an `uploadId`. `PUT` the raw file body to `uploadUrl` within 1 hour, wit
  name: Reonic Upload API
  slug: reonic-upload-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Members of your workspace, such as employees. Not to be confused with [**Contacts**](#tag/contacts), which represent external people like customers or leads.
  name: Reonic Users API
  slug: reonic-users-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Your company's shared knowledge base — pages and folders. > [!warning] > **Beta:** These endpoints are in beta and may change as the service evolves. Please report issues or unexpected behavior to our
  name: Reonic Wiki API
  slug: reonic-wiki-api
- baseURL: https://api.reonic.de/rest/v3/
  baseurl_source: declared
  description: Webhooks notify your systems the moment something happens in Reonic. For example when a project is created or an offer is signed. Instead of repeatedly polling the API for changes, you give Reonic a U
  name: Reonic Webhooks API
  slug: reonic-webhooks-api
artifact_total: 67
asyncapis:
- description: Event surface for the Reonic REST API v3. Reonic POSTs a signed JSON body (HMAC SHA-256, X-Reonic-Signature) to your configured HTTPS endpoint when a selected event occurs. Payloads are thin (ids only
  name: Reonic Webhooks
  slug: reonic-webhooks-asyncapi
- description: ''
  name: Reonic Webhooks
  slug: reonic-webhooks
collections:
- collection_type: open
  name: Reonic REST Api v3 Activities API
  slug: open-reonic-activities-api
- collection_type: open
  name: Reonic REST Api v3 Activities Appointments API
  slug: open-reonic-appointments-api
- collection_type: open
  name: Reonic REST Api v3 Activities Calendar Categories API
  slug: open-reonic-calendar-categories-api
- collection_type: open
  name: Reonic REST Api v3 Activities Calendars API
  slug: open-reonic-calendars-api
- collection_type: open
  name: Reonic REST Api v3 Activities Checklist Templates API
  slug: open-reonic-checklist-templates-api
- collection_type: open
  name: Reonic REST Api v3 Activities Checklists API
  slug: open-reonic-checklists-api
- collection_type: open
  name: Reonic REST Api v3 Activities Commercial Projects API
  slug: open-reonic-commercial-projects-api
- collection_type: open
  name: Reonic REST Api v3 Activities Components API
  slug: open-reonic-components-api
- collection_type: open
  name: Reonic REST Api v3 Activities Contacts API
  slug: open-reonic-contacts-api
- collection_type: open
  name: Reonic REST Api v3 Activities File Folders API
  slug: open-reonic-file-folders-api
- collection_type: open
  name: Reonic REST Api v3 Activities Files API
  slug: open-reonic-files-api
- collection_type: open
  name: Reonic REST Api v3 Activities Kanban Boards API
  slug: open-reonic-kanban-boards-api
- collection_type: open
  name: Reonic REST Api v3 Activities Kanban Columns API
  slug: open-reonic-kanban-columns-api
- collection_type: open
  name: Reonic REST Api v3 Activities Lead Sources API
  slug: open-reonic-lead-sources-api
- collection_type: open
  name: Reonic REST Api v3 Activities Links API
  slug: open-reonic-links-api
- collection_type: open
  name: Reonic REST Api v3 Activities Notes API
  slug: open-reonic-notes-api
- collection_type: open
  name: Reonic REST Api v3 Activities Offer Templates API
  slug: open-reonic-offer-templates-api
- collection_type: open
  name: Reonic REST Api v3 Activities Photogrammetry API
  slug: open-reonic-photogrammetry-api
- collection_type: open
  name: Reonic REST Api v3 Activities Planning Packages API
  slug: open-reonic-planning-packages-api
- collection_type: open
  name: Reonic REST Api v3 Activities Planning Templates API
  slug: open-reonic-planning-templates-api
- collection_type: open
  name: Reonic REST Api v3 Activities Residential Projects API
  slug: open-reonic-residential-projects-api
- collection_type: open
  name: Reonic REST Api v3 Activities Signature Requests API
  slug: open-reonic-signature-requests-api
- collection_type: open
  name: Reonic REST Api v3 Activities Tags API
  slug: open-reonic-tags-api
- collection_type: open
  name: Reonic REST Api v3 Activities Tasks API
  slug: open-reonic-tasks-api
- collection_type: open
  name: Reonic REST Api v3 Activities Teams API
  slug: open-reonic-teams-api
- collection_type: open
  name: Reonic REST Api v3 Activities Time Tracking API
  slug: open-reonic-time-tracking-api
- collection_type: open
  name: Reonic REST Api v3 Activities Upload API
  slug: open-reonic-upload-api
- collection_type: open
  name: Reonic REST Api v3 Activities Users API
  slug: open-reonic-users-api
- collection_type: open
  name: Reonic REST Api v3 Activities Wiki API
  slug: open-reonic-wiki-api
common:
- group: other
  href: https://artifacts.apis.io/reonic/capabilities/reonic-capability-edges.yml
  title: Reonic Business Capability Map
  type: CapabilityMap
  url: capabilities/reonic-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/reonic/overlays/reonic-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/reonic-v3-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.reonic.de/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reonic.de/docs/category/integrationen/
- group: docs
  title: ''
  type: APIReference
  url: https://api.reonic.de/rest/v3/docs
- group: company
  title: ''
  type: Blog
  url: https://reonic.com/de-de/blog/
- group: operate
  title: ''
  type: Support
  url: mailto:support@reonic.de
- group: start
  title: ''
  type: SignUp
  url: https://portal.reonic.de
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reonic.com/de-de/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reonic.com/de-de/legal/dataprotection/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reonic
- group: auth
  href: https://artifacts.apis.io/reonic/authentication/reonic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reonic-authentication.yml
- group: design
  href: https://artifacts.apis.io/reonic/conventions/reonic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reonic-conventions.yml
- group: design
  href: https://artifacts.apis.io/reonic/errors/reonic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reonic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reonic/lifecycle/reonic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/reonic-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/reonic/lifecycle/reonic-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/reonic-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/reonic/changelog/reonic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/reonic-changelog.yml
- group: design
  href: https://artifacts.apis.io/reonic/conformance/reonic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reonic-conformance.yml
- group: design
  href: https://artifacts.apis.io/reonic/data-model/reonic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reonic-data-model.yml
- group: agent
  href: https://artifacts.apis.io/reonic/well-known/reonic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/reonic-well-known.yml
- group: docs
  href: https://artifacts.apis.io/reonic/asyncapi/reonic-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/reonic-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/reonic/asyncapi/reonic-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/reonic-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/reonic/mcp/reonic-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/reonic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/reonic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/reonic/llms/reonic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reonic-llms.txt
- group: agent
  href: https://artifacts.apis.io/reonic/agentic-access/reonic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reonic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/reonic/security/reonic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reonic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reonic.de
- group: commercial
  href: https://artifacts.apis.io/reonic/terms/reonic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reonic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reonic/privacy/reonic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reonic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reonic/eligibility/reonic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reonic-eligibility.yml
created: '2026-07-17'
description: Reonic is a German climate-tech company (founded 2021, Augsburg) building an AI-powered operating system for renewable-energy installers. Its platform covers the full workflow for selling and installing photovoltaic systems, heat pumps, EV chargers, and battery storage — CRM and lead management, 3D roof planning and shading simulation, instant pricing, proposal generation with digital signature, project and installation tracking, and documentation. The Reonic REST API v3 exposes 111 endpoints across 33 resource areas (contacts, residential and commercial projects, tasks, files, components, planning templates, time tracking, wiki, photogrammetry, and more), authenticated with rnc_v3_ API keys, plus a 17-event signed webhook surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reonic.png
layout: provider
modified: '2026-07-20'
name: Reonic
nav: Providers
network: true
overview: 'Reonic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including Activities API, Appointments API, Calendar Categories API, and 27 more. Tagged areas include Company, Climate Energy, Solar, Renewable Energy, and Photovoltaics.


  The Reonic catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Reonic''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, changelog, and 24 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Reonic API Rules
  rule_count: 61
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 8
  slug: reonic-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.55
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 59.1
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/reonic/reonic-2026-08-17T081520.png
security:
- kind: authentication
  name: Reonic Authentication
  slug: reonic-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Reonic Domain Security
  slug: reonic-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Consume and verify Reonic webhooks
  slug: reonic-consume-webhooks
  url: https://artifacts.apis.io/reonic/skills/reonic-consume-webhooks.md
- name: Create a lead and residential project in Reonic
  slug: reonic-create-lead
  url: https://artifacts.apis.io/reonic/skills/reonic-create-lead.md
slug: reonic
tags:
- Company
- Climate Energy
- Solar
- Renewable Energy
- Photovoltaics
- Heat Pumps
- Installer Software
- Software-as-a-Service
- CRM
- Project Management
website: https://reonic.de
---
