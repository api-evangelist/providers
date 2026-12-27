---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: Ditto (dittowords.com) Agentic Access
  operation_count: 52
  slug: dittowords-agentic-access
  summary_line: 52 operations · 35 acting
api_count: 2
apis:
- baseURL: https://api.dittowords.com/v2
  baseurl_source: declared
  description: The Activity API from Ditto (dittowords.com) — 1 operation(s) for activity.
  name: Ditto (dittowords.com) Activity API
  phrasing_intents:
  - id: getActivity
    intent: List change events in the workspace
    question: What changes have happened in my Ditto workspace recently?
  phrasing_ops: 1
  slug: dittowords-activity-api
- baseURL: https://api.dittowords.com/v2
  baseurl_source: declared
  description: The Component Folders API from Ditto (dittowords.com) — 1 operation(s) for component folders.
  name: Ditto (dittowords.com) Component Folders API
  phrasing_intents:
  - id: getComponentFolders
    intent: List component library folders
    question: What folders are in my component library?
  - id: postComponentFolders
    intent: Create component folders
    question: How do I create new folders in the component library?
  - id: patchComponentFolders
    intent: Update component folders
    question: Can I rename a component folder?
  - id: deleteComponentFolders
    intent: Delete component folders
    question: How do I delete folders from the component library?
  phrasing_ops: 4
  slug: dittowords-component-folders-api
- baseURL: https://api.dittowords.com/v1
  baseurl_source: declared
  description: The Components API from Ditto (dittowords.com) — 8 operation(s) for components.
  name: Ditto (dittowords.com) Components API
  phrasing_intents:
  - id: getComponents
    intent: List the text components in my workspace
    question: Which reusable text components exist in my Dittowords workspace?
  - id: putComponents
    intent: Update a component's text variant
    question: How do I change the text of one variant of a component?
  - id: postComponents
    intent: Import components from a file
    question: How do I bulk import components from a file?
  - id: patchComponents
    intent: Update base or variant text on components
    question: How do I change the base text of several components at once?
  - id: deleteComponents
    intent: Delete library components
    question: How do I remove components from my library?
  - id: getComponentsExport
    intent: Export components in a format
    question: How do I export my components as iOS strings?
  - id: postComponentsPublish
    intent: Publish a text item as a library component
    question: How do I turn a text item into a reusable library component?
  - id: patchComponentsLink
    intent: Link text items to a component
    question: How do I make text items use a component's text?
  phrasing_ops: 14
  slug: dittowords-components-api
- baseURL: https://api.dittowords.com/v1
  baseurl_source: declared
  description: The Components Folders API from Ditto (dittowords.com) — 2 operation(s) for components folders.
  name: Ditto (dittowords.com) Components Folders API
  phrasing_intents:
  - id: getComponentFolders
    intent: List component folders
    question: What component folders exist in my Ditto workspace?
  - id: getComponentFoldersByApiIdComponents
    intent: List components in a component folder
    question: What components are in a particular component folder?
  phrasing_ops: 2
  slug: dittowords-components-folders-api
- baseURL: https://api.dittowords.com/v2
  baseurl_source: declared
  description: The Project Blocks API from Ditto (dittowords.com) — 1 operation(s) for project blocks.
  name: Ditto (dittowords.com) Project Blocks API
  phrasing_intents:
  - id: getProjectBlocks
    intent: List a project's blocks
    question: What blocks are in my Ditto project?
  - id: postProjectBlocks
    intent: Create blocks in a project
    question: How do I add new blocks to a Ditto project?
  - id: patchProjectBlocks
    intent: Update blocks in a project
    question: How do I rename or reposition blocks in a project?
  - id: deleteProjectBlocks
    intent: Delete blocks from a project
    question: How do I remove blocks from a project?
  phrasing_ops: 4
  slug: dittowords-project-blocks-api
- baseURL: https://api.dittowords.com/v1
  baseurl_source: declared
  description: The Projects API from Ditto (dittowords.com) — 4 operation(s) for projects.
  name: Ditto (dittowords.com) Projects API
  phrasing_intents:
  - id: getProjects
    intent: List Ditto projects
    question: Which Ditto projects exist in my workspace?
  - id: postProjects
    intent: Create a Ditto project
    question: How do I create a new Ditto project for my text items?
  - id: getProjectsById
    intent: Fetch a Ditto project's text
    question: How do I read the text of a Ditto project?
  - id: getProjectsByIdComponents
    intent: Fetch a project's components
    question: Which components are used in a Ditto project?
  - id: patchProjectsByProjectId
    intent: Rename or reconnect a Ditto project
    question: How do I rename a Ditto project?
  phrasing_ops: 5
  slug: dittowords-projects-api
- baseURL: https://api.dittowords.com/v2
  baseurl_source: declared
  description: The Statuses API from Ditto (dittowords.com) — 1 operation(s) for statuses.
  name: Ditto (dittowords.com) Statuses API
  phrasing_intents:
  - id: getStatuses
    intent: List the workflow statuses in a Ditto workspace
    question: What statuses can I set text items and library components to, in order?
  phrasing_ops: 1
  slug: dittowords-statuses-api
- baseURL: https://api.dittowords.com/v2
  baseurl_source: declared
  description: The Text Items API from Ditto (dittowords.com) — 3 operation(s) for text items.
  name: Ditto (dittowords.com) Text Items API
  phrasing_intents:
  - id: getTextItems
    intent: List text items in a workspace
    question: Which text items are in my Ditto workspace?
  - id: postTextItems
    intent: Create text items in a project
    question: How do I create text items with plural forms and variants?
  - id: putTextItems
    intent: Bulk update text items (deprecated)
    question: Is there a deprecated bulk update for text items?
  - id: patchTextItems
    intent: Update text items' text or attributes
    question: How do I change the base text of several text items at once?
  - id: deleteTextItems
    intent: Delete text items by developer ID
    question: How do I delete text items from Ditto?
  - id: getTextItemsExport
    intent: Export text items
    question: How do I export text items as iOS strings?
  - id: postTextItemsLinkFigmaNodes
    intent: Link Figma nodes to text items
    question: How do I link Figma text nodes to existing text items?
  phrasing_ops: 7
  slug: dittowords-text-items-api
- baseURL: https://api.dittowords.com/v1
  baseurl_source: declared
  description: The Variables API from Ditto (dittowords.com) — 1 operation(s) for variables.
  name: Ditto (dittowords.com) Variables API
  phrasing_intents:
  - id: getVariables
    intent: List workspace variables
    question: Which variables are defined in my workspace?
  - id: postVariables
    intent: Create workspace variables
    question: How do I add a new variable to my workspace?
  - id: patchVariables
    intent: Rename or change variables
    question: Can I rename a variable or change its type or value?
  - id: deleteVariables
    intent: Delete workspace variables
    question: How do I permanently remove variables from my workspace?
  phrasing_ops: 4
  slug: dittowords-variables-api
- baseURL: https://api.dittowords.com/v1
  baseurl_source: declared
  description: The Variants API from Ditto (dittowords.com) — 1 operation(s) for variants.
  name: Ditto (dittowords.com) Variants API
  phrasing_intents:
  - id: getVariants
    intent: List variants in my workspace
    question: What variants exist in my Dittowords workspace?
  - id: postVariants
    intent: Create variants
    question: How do I add a new locale variant to my workspace?
  - id: patchVariants
    intent: Update variants
    question: How do I rename an existing variant?
  - id: deleteVariants
    intent: Delete variants
    question: Can I delete a variant I no longer use?
  phrasing_ops: 4
  slug: dittowords-variants-api
- baseURL: https://api.dittowords.com/v2
  baseurl_source: declared
  description: The Styleguides API from Ditto (dittowords.com) — 2 operation(s) for styleguides.
  name: Ditto (dittowords.com) Styleguides API
  phrasing_intents:
  - id: getStyleguides
    intent: List style guides and their rules
    question: Which style guides exist in my Ditto workspace?
  - id: postStyleguides
    intent: Create a style guide
    question: How do I create a new style guide for my team?
  - id: patchStyleguides
    intent: Update a style guide
    question: How do I rename a style guide?
  - id: postStyleguidesRules
    intent: Add rules to a style guide section
    question: How do I add a new rule to a style guide section?
  - id: patchStyleguidesRules
    intent: Update style guide rules
    question: How do I edit existing style guide rules?
  - id: deleteStyleguidesRules
    intent: Delete style guide rules
    question: How do I permanently remove style guide rules?
  phrasing_ops: 6
  slug: dittowords-styleguides-api
artifact_total: 18
asyncapis:
- description: ''
  name: Dittowords Webhooks
  slug: dittowords-webhooks
common:
- group: other
  href: https://artifacts.apis.io/dittowords/capabilities/dittowords-capability-edges.yml
  title: Ditto (dittowords.com) Business Capability Map
  type: CapabilityMap
  url: capabilities/dittowords-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dittowords/agentic-access/dittowords-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dittowords-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dittowords/plans/dittowords-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dittowords-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dittowords/rules/dittowords-rules.yml
  title: ''
  type: Spectral
  url: rules/dittowords-rules.yml
- group: design
  href: https://artifacts.apis.io/dittowords/vocabulary/dittowords-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dittowords-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dittowords/asyncapi/dittowords-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dittowords-webhooks.yml
- group: build
  href: https://artifacts.apis.io/dittowords/cli/dittowords-cli.yml
  title: ''
  type: CLI
  url: cli/dittowords-cli.yml
- group: operate
  href: https://artifacts.apis.io/dittowords/changelog/dittowords-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dittowords-changelog.yml
- group: auth
  href: https://artifacts.apis.io/dittowords/authentication/dittowords-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dittowords-authentication.yml
- group: design
  href: https://artifacts.apis.io/dittowords/errors/dittowords-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dittowords-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dittowords/conformance/dittowords-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dittowords-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dittowords/llms/dittowords-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dittowords-llms.txt
- group: other
  href: https://artifacts.apis.io/dittowords/a2a/dittowords-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/dittowords-a2a.yml
- group: auth
  href: https://artifacts.apis.io/dittowords/well-known/dittowords-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dittowords-help-security.txt
- group: agent
  href: https://artifacts.apis.io/dittowords/well-known/dittowords-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dittowords-well-known.yml
- group: other
  href: https://artifacts.apis.io/dittowords/hosts/dittowords-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dittowords-hosts.yml
- group: other
  href: https://artifacts.apis.io/dittowords/vendors/dittowords-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dittowords-vendors.yml
- group: build
  href: https://artifacts.apis.io/dittowords/packages/dittowords-packages.yml
  title: ''
  type: SDKs
  url: packages/dittowords-packages.yml
- group: build
  href: https://artifacts.apis.io/dittowords/packages/dittowords-packages.yml
  title: ''
  type: Packages
  url: packages/dittowords-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.dittowords.com/en/
- group: operate
  title: ''
  type: Roadmap
  url: https://www.dittowords.com/ai/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dittowords.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.dittowords.com/whats-new
- group: company
  title: ''
  type: Blog
  url: https://www.dittowords.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.dittowords.com/ditto-specs-cli-reference/setup
- group: docs
  title: ''
  type: Documentation
  url: https://developer.dittowords.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.dittowords.com\
- group: docs
  title: ''
  type: APIReference
  url: https://developer.dittowords.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dittowords
- group: auth
  href: https://artifacts.apis.io/dittowords/security/dittowords-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dittowords-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dittowords.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dittowords/ditto-agent-setup
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developer.dittowords.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developer.dittowords.com/.well-known/skills/index.json
created: '2026-10-27'
description: Ditto is a content system for product copy, providing structured context behind every word to ensure accuracy, consistency, and on‑brand messaging across all channels. It leverages AI to generate, integrate, and ship product copy, supporting multilingual localization and brand guidelines by default.
finops:
- has_sources: true
  method: derived
  name: Ditto (dittowords.com) Finops
  primary_unit: ''
  service_category: ''
  slug: dittowords-finops
  template: true
image: https://www.dittowords.com/assets/webflow/674e3a7fec86042fe6cf1e43/68a75848e908bcfc140ff92a_D.%20Logo.png
layout: provider
modified: '2026-10-27'
name: Ditto (dittowords.com)
nav: Providers
network: true
overview: 'Ditto (dittowords.com) publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Activity API, Component Folders API, Components API, and 8 more. Tagged areas include Company, Artificial Intelligence, Content, Localization, and Software-as-a-Service.


  The Ditto (dittowords.com) catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ditto (dittowords.com)''s developer surface includes CLI, changelog, authentication, support, pricing, engineering blog, getting-started guide, and 27 more developer resources.'
plans:
- name: Ditto (dittowords.com) Plans Pricing
  plan_count: 3
  slug: dittowords-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Ditto (dittowords.com) API Rules
  rule_count: 50
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 3
  slug: dittowords-rules
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 52.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.28
  coverage:
    artifact_dirs: 33
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 59.8
    developer_ergonomics: 73.7
    discoverability: 83.9
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/dittowords/dittowords-2026-11-03T130812.png
security:
- kind: authentication
  name: Ditto (dittowords.com) Authentication
  slug: dittowords-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ditto (dittowords.com) Domain Security
  slug: dittowords-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dittowords
tags:
- Company
- Artificial Intelligence
- Content
- Localization
- Software-as-a-Service
website: https://www.dittowords.com/
---
