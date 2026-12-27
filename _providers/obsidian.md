---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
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
    event_surface_described: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Obsidian Agentic Access
  operation_count: 31
  slug: obsidian-agentic-access
  summary_line: 31 operations · 18 acting
api_count: 1
apis:
- description: In-app TypeScript/JavaScript Plugin API for building Obsidian plugins. Plugins access the Vault, Workspace, MetadataCache, file system, command palette, settings, editor, and Markdown post-processing.
  name: Obsidian Plugin API
  slug: obsidian-plugin-api
- baseURL: local
  baseurl_source: declared
  description: The Active File API from Obsidian — 1 operation(s) for active file.
  name: Obsidian Active File API
  phrasing_intents:
  - id: deleteActive
    intent: Delete the active file
    question: How do I delete the note I currently have open?
  - id: getActive
    intent: Read the active file
    question: What is the content of the note I have open in Obsidian?
  - id: patchActive
    intent: Insert into the active file
    question: How do I insert a new bullet point under a heading in my open note?
  - id: postActive
    intent: Append to the active file
    question: How do I add a bullet point to the end of my open note?
  - id: putActive
    intent: Replace the active file's content
    question: How do I overwrite the whole note I have open?
  phrasing_ops: 5
  slug: obsidian-active-file-api
- baseURL: local
  baseurl_source: declared
  description: The Commands API from Obsidian — 2 operation(s) for commands.
  name: Obsidian Commands API
  phrasing_intents:
  - id: getCommands
    intent: List available Obsidian commands
    question: Which commands can I run in Obsidian through the local REST API?
  - id: postCommandsByCommandId
    intent: Execute an Obsidian command
    question: How do I run a specific Obsidian command by its ID?
  phrasing_ops: 2
  slug: obsidian-commands-api
- baseURL: local
  baseurl_source: declared
  description: The Open API from Obsidian — 1 operation(s) for open.
  name: Obsidian Open API
  phrasing_intents:
  - id: postOpenByFilename
    intent: Open a document in the editor
    question: How do I open a file in the Obsidian editor?
  phrasing_ops: 1
  slug: obsidian-open-api
- baseURL: local
  baseurl_source: declared
  description: The Periodic Notes API from Obsidian — 2 operation(s) for periodic notes.
  name: Obsidian Periodic Notes API
  phrasing_intents:
  - id: deletePeriodicByPeriod
    intent: Delete the current periodic note for a period
    question: How do I delete my current periodic note for a period?
  - id: getPeriodicByPeriod
    intent: Get the current periodic note for a period
    question: What is in my current daily or weekly periodic note right now?
  - id: patchPeriodicByPeriod
    intent: Insert content into a periodic note section
    question: How do I insert a bullet point under a heading in my periodic note?
  - id: postPeriodicByPeriod
    intent: Append to the current periodic note for a period
    question: How do I add a daily journal entry to my current periodic note?
  - id: putPeriodicByPeriod
    intent: Replace the current periodic note for a period
    question: How do I overwrite the whole content of my current periodic note?
  - id: deletePeriodicByPeriodByYearByMonthByDay
    intent: Delete a periodic note for a specific date
    question: How do I delete a periodic note for one day?
  - id: getPeriodicByPeriodByYearByMonthByDay
    intent: Get a periodic note for a specific date
    question: What did I write in my periodic note on a particular day?
  - id: patchPeriodicByPeriodByYearByMonthByDay
    intent: Patch a section of a dated periodic note
    question: Can I change just one heading or block inside a periodic note for a specific date?
  phrasing_ops: 10
  slug: obsidian-periodic-notes-api
- baseURL: local
  baseurl_source: declared
  description: The Search API from Obsidian — 2 operation(s) for search.
  name: Obsidian Search API
  phrasing_intents:
  - id: postSearch
    intent: Search the vault with a query
    question: How do I search my vault for files matching a query?
  - id: postSearchSimple
    intent: Search the vault for text
    question: How do I search my vault for a word or phrase?
  phrasing_ops: 2
  slug: obsidian-search-api
- baseURL: local
  baseurl_source: declared
  description: The System API from Obsidian — 3 operation(s) for system.
  name: Obsidian System API
  phrasing_intents:
  - id: getRoot
    intent: Check the server and my auth status
    question: Is the local REST API server up and what is my authentication status?
  - id: getObsidianLocalRestApiCrt
    intent: Get the API certificate
    question: What certificate does the local REST API use?
  - id: getOpenapiYaml
    intent: Get the API description
    question: Where is the OpenAPI document describing the local REST API?
  phrasing_ops: 3
  slug: obsidian-system-api
- baseURL: local
  baseurl_source: declared
  description: The Tags API from Obsidian — 1 operation(s) for tags.
  name: Obsidian Tags API
  phrasing_intents:
  - id: getTags
    intent: List all tags in the vault
    question: What tags exist across all my Obsidian files?
  phrasing_ops: 1
  slug: obsidian-tags-api
- baseURL: local
  baseurl_source: declared
  description: The Vault Directories API from Obsidian — 2 operation(s) for vault directories.
  name: Obsidian Vault Directories API
  phrasing_intents:
  - id: getVault
    intent: List root files of the vault
    question: Which files sit in the root of my Obsidian vault?
  - id: getVaultByPathToDirectory
    intent: List files in a vault directory
    question: How do I list the files inside a subdirectory of my vault?
  phrasing_ops: 2
  slug: obsidian-vault-directories-api
- baseURL: local
  baseurl_source: declared
  description: The Vault Files API from Obsidian — 1 operation(s) for vault files.
  name: Obsidian Vault Files API
  phrasing_intents:
  - id: deleteVaultByFilename
    intent: Delete a file from the vault
    question: How do I delete a note from my Obsidian vault?
  - id: getVaultByFilename
    intent: Read a file from the vault
    question: How do I read the content of a file in my Obsidian vault?
  - id: patchVaultByFilename
    intent: Insert content into a note
    question: How do I insert text into a note relative to a heading or block?
  - id: postVaultByFilename
    intent: Append content to a file
    question: How do I append text to the end of a note that already exists?
  - id: putVaultByFilename
    intent: Create or overwrite a file in the vault
    question: How do I create a new note in my vault or overwrite an existing one?
  phrasing_ops: 5
  slug: obsidian-vault-files-api
artifact_total: 32
collections:
- collection_type: open
  name: Local REST API for Obsidian Active File API
  slug: open-obsidian-active-file-api
- collection_type: open
  name: Local REST API for Obsidian Active File Commands API
  slug: open-obsidian-commands-api
- collection_type: open
  name: Local REST API for Obsidian Active File Open API
  slug: open-obsidian-open-api
- collection_type: open
  name: Local REST API for Obsidian Active File Periodic Notes API
  slug: open-obsidian-periodic-notes-api
- collection_type: open
  name: Local REST API for Obsidian Active File Search API
  slug: open-obsidian-search-api
- collection_type: open
  name: Local REST API for Obsidian Active File System API
  slug: open-obsidian-system-api
- collection_type: open
  name: Local REST API for Obsidian Active File Tags API
  slug: open-obsidian-tags-api
- collection_type: open
  name: Local REST API for Obsidian Active File Vault Directories API
  slug: open-obsidian-vault-directories-api
- collection_type: open
  name: Local REST API for Obsidian Active File Vault Files API
  slug: open-obsidian-vault-files-api
common:
- group: agent
  href: https://artifacts.apis.io/obsidian/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/obsidian/rules/obsidian-rules.yml
  title: ''
  type: Spectral
  url: rules/obsidian-rules.yml
- group: design
  href: https://artifacts.apis.io/obsidian/json-ld/obsidian-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/obsidian-context.jsonld
- group: design
  href: https://artifacts.apis.io/obsidian/vocabulary/obsidian-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/obsidian-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/obsidian/data-model/obsidian-data-model.yml
  title: ''
  type: DataModel
  url: data-model/obsidian-data-model.yml
- group: design
  href: https://artifacts.apis.io/obsidian/errors/obsidian-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/obsidian-problem-types.yml
- group: design
  href: https://artifacts.apis.io/obsidian/conformance/obsidian-conformance.yml
  title: ''
  type: Conformance
  url: conformance/obsidian-conformance.yml
- group: other
  href: https://artifacts.apis.io/obsidian/overlays/obsidian-active-file-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/obsidian-active-file-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/obsidian/llms/obsidian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/obsidian-llms.txt
- group: other
  href: https://artifacts.apis.io/obsidian/hosts/obsidian-hosts.yml
  title: ''
  type: Hosts
  url: hosts/obsidian-hosts.yml
- group: build
  href: https://artifacts.apis.io/obsidian/integrations/obsidian-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/obsidian-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/obsidian/vendors/obsidian-vendors.yml
  title: ''
  type: Vendors
  url: vendors/obsidian-vendors.yml
- group: build
  href: https://artifacts.apis.io/obsidian/packages/obsidian-packages.yml
  title: ''
  type: Packages
  url: packages/obsidian-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://obsidian.md/terms
- group: operate
  title: ''
  type: Support
  url: https://obsidian.md/help/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.obsidian.md
- group: auth
  title: ''
  type: Security
  url: https://obsidian.md/security
- group: operate
  title: ''
  type: Roadmap
  url: https://obsidian.md/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://obsidian.md/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://obsidian.md/changelog
- group: other
  href: https://artifacts.apis.io/obsidian/capabilities/obsidian-capability-edges.yml
  title: Obsidian Business Capability Map
  type: CapabilityMap
  url: capabilities/obsidian-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/obsidian/agentic-access/obsidian-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/obsidian-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/obsidian/security/obsidian-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/obsidian-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/obsidian/security/obsidian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obsidian-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/obsidian/authentication/obsidian-authentication.yml
  title: ''
  type: Authentication
  url: authentication/obsidian-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/obsidianmd
- group: company
  title: ''
  type: Website
  url: https://obsidian.md/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.obsidian.md/Home
- group: commercial
  title: ''
  type: Pricing
  url: https://obsidian.md/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/obsidianmd
- group: commercial
  href: https://artifacts.apis.io/obsidian/plans/obsidian-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/obsidian-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/obsidian/rate-limits/obsidian-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/obsidian-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/obsidian/finops/obsidian-finops.yml
  title: ''
  type: FinOps
  url: finops/obsidian-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.obsidian.md/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://obsidian.md/feed.xml
- group: other
  title: ''
  type: ProductPage
  url: https://obsidian.md/sync
- group: other
  title: ''
  type: ProductPage
  url: https://obsidian.md/publish
coverage:
  checked: '2026-12-10'
  detail: Docs site returns HTML shell for openapi.json, no machine-readable spec.
  evidence:
  - status: 200
    url: https://docs.obsidian.md/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-08'
description: Obsidian is a local‑first knowledge base and note‑taking application that stores your notes as plain Markdown files, giving you full control over your data. The company emphasizes privacy, durability, and flexibility, offering a free core app that runs on Windows, macOS, Linux, iOS, and Android. While Obsidian does not provide a hosted SaaS API, developers can interact programmatically via the in‑app Plugin API for community‑built extensions, the community‑maintained Local REST API plugin that exposes vault operations over a local HTTPS endpoint, and optional paid services such as Obsidian Sync for encrypted cloud synchronization and Obsidian Publish for public website hosting. These tools enable both offline and online workflows while keeping user data under the owner’s control.
finops:
- has_sources: true
  method: generated
  name: Obsidian Finops
  primary_unit: ''
  service_category: Productivity
  slug: obsidian-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/obsidian.png
json_schemas:
- name: NoteJson
  property_count: 5
  slug: obsidian-note-json
jsonld:
- class_count: 2
  name: Obsidian Context
  property_count: 7
  slug: obsidian-context
layout: provider
modified: '2026-07-25'
name: Obsidian
nav: Providers
network: true
overview: 'Obsidian publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Active File API, Commands API, Open API, and 7 more. Tagged areas include Productivity, Knowledge Management, Markdown, Notes, and Local-First.


  The Obsidian catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Obsidian''s developer surface includes support, changelog, authentication, documentation, pricing, GitHub presence, engineering blog, and 30 more developer resources.'
plans:
- name: Obsidian Plans Pricing
  plan_count: 5
  slug: obsidian-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: Obsidian Rate Limits
  slug: obsidian-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Obsidian API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 5
  slug: obsidian-rules
score:
  band: developing
  composite: 50.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 47.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.29
  coverage:
    artifact_dirs: 32
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 43.6
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/obsidian/obsidian-2026-06-20T190555.png
security:
- kind: authentication
  name: Obsidian Authentication
  slug: obsidian-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Obsidian Domain Security
  slug: obsidian-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Obsidian Vulnerability Disclosure
  slug: obsidian-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: obsidian-execute-command
  slug: obsidian-execute-command
  url: https://artifacts.apis.io/obsidian/skills/obsidian-execute-command.md
- name: obsidian-update-active-file
  slug: obsidian-update-active-file
  url: https://artifacts.apis.io/obsidian/skills/obsidian-update-active-file.md
- name: obsidian-vault-file-create-or-update
  slug: obsidian-vault-file-create-or-update
  url: https://artifacts.apis.io/obsidian/skills/obsidian-vault-file-create-or-update.md
slug: obsidian
tags:
- Productivity
- Knowledge Management
- Markdown
- Notes
- Local-First
website: https://obsidian.md/
---
