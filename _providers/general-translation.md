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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 34.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: General Translation Agentic Access
  operation_count: 48
  slug: general-translation-agentic-access
  summary_line: 48 operations · 30 acting
api_count: 1
apis:
- baseURL: https://api2.gtx.dev
  baseurl_source: declared
  description: Generate translation context such as glossaries and instructions.
  name: General Translation Context API
  phrasing_intents:
  - id: generateProjectContext
    intent: Generate translation context for a project
    question: How do I generate glossaries and translation instructions for a new project?
  phrasing_ops: 1
  slug: general-translation-context-api
- baseURL: https://api2.gtx.dev
  baseurl_source: declared
  description: Upload, download, publish, move, and inspect project files.
  name: General Translation Files API
  phrasing_intents:
  - id: getTranslationStatus
    intent: Get translation progress per locale for a file
    question: How far along is each locale's translation of a specific source file?
  - id: submitUserEditDiffs
    intent: Overwrite translations with user edits
    question: How do I push my own translated content back into the project?
  - id: processFileMoves
    intent: Move or rename source files
    question: How do I rename a source file and carry its translations along?
  - id: getOrphanedFiles
    intent: Find files on a branch not in a list
    question: Which files on a branch are no longer referenced in my file list?
  - id: getFileInfo
    intent: Get metadata for source and translated files
    question: What are the details of a source file and its translations?
  - id: downloadFiles
    intent: Download up to 100 source or translated files
    question: How do I download many source or translated files in one request?
  - id: downloadFile
    intent: Download a single source or translated file
    question: How do I download one source file for a specific locale?
  - id: publishFiles
    intent: Publish or unpublish translated files to the CDN
    question: How do I publish translated files so they go live?
  phrasing_ops: 10
  slug: general-translation-files-api
- baseURL: https://api2.gtx.dev
  baseurl_source: declared
  description: Read and update project information.
  name: General Translation Project API
  phrasing_intents:
  - id: getProjectInfo
    intent: Get a translation project's details
    question: What locales does a translation project support and is auto-approval on?
  - id: updateProjectInfo
    intent: Change a translation project's default locale or CDN
    question: Can I change the default locale of a translation project?
  - id: getBranchInfo
    intent: Get information about a project's branches
    question: What are the default and named branches of a translation project?
  - id: createBranch
    intent: Create a new branch or rename the default branch
    question: How do I create a new branch in a translation project?
  - id: createTag
    intent: Create or update a tag on file versions
    question: Can I tag a set of file versions with a message?
  - id: uploadAssets
    intent: Upload OpenType or TrueType fonts for Lottie translations
    question: How do I upload Lottie fonts for translations?
  - id: createProjectApiKey
    intent: Create a project API key
    question: How do I generate a new API key for a translation project?
  - id: listProjects
    intent: List translation projects
    question: Which translation projects am I a member of?
  phrasing_ops: 10
  slug: general-translation-project-api
- baseURL: https://api2.gtx.dev
  baseurl_source: declared
  description: Translate content at runtime and queue files for translation.
  name: General Translation API
  phrasing_intents:
  - id: getTranslationJobInfo
    intent: Check translation job status
    question: How do I check whether my translation jobs have finished?
  - id: enqueueFileTranslations
    intent: Queue files for translation
    question: How do I send uploaded source files to be translated in the background?
  - id: translate
    intent: Translate text at runtime
    question: Can I translate strings or Markdown documents on the fly without queuing them?
  phrasing_ops: 3
  slug: general-translation-translation-api
- baseURL: https://api2.gtx.dev
  baseurl_source: declared
  description: Manage context groups, glossary terms, custom prompts, and project assignments.
  name: General Translation Context Management API
  phrasing_intents:
  - id: listProjectContextGroups
    intent: List a project's context groups
    question: Which context groups are assigned to my project?
  - id: getProjectContextGroup
    intent: Get one context group on a project
    question: What priority does a specific context group have on my project?
  - id: assignContextGroup
    intent: Assign a context group to a project
    question: How do I assign a context group to one of my projects?
  - id: unassignContextGroup
    intent: Remove a context group from a project
    question: How do I take a context group off a project?
  - id: reorderContextGroup
    intent: Move a context group in a project
    question: Can I change the priority order of context groups on a project?
  - id: listContextGroups
    intent: List an organization's context groups
    question: What context groups exist across my organization?
  - id: createContextGroup
    intent: Create an empty context group
    question: How do I create a new context group for my organization?
  - id: getContextGroup
    intent: Get a context group's name
    question: What is the name of a given context group?
  phrasing_ops: 24
  slug: general-translation-context-management-api
artifact_total: 31
asyncapis:
- description: ''
  name: General Translation Webhooks
  slug: general-translation-webhooks
collections:
- collection_type: postman
  name: General Translation Branches API
  slug: postman-general-translation-branches-api
- collection_type: postman
  name: General Translation Branches Context API
  slug: postman-general-translation-context-api
- collection_type: postman
  name: General Translation Branches Files API
  slug: postman-general-translation-files-api
- collection_type: postman
  name: General Translation Branches Jobs API
  slug: postman-general-translation-jobs-api
- collection_type: postman
  name: General Translation Branches Project API
  slug: postman-general-translation-project-api
- collection_type: postman
  name: General Translation Branches Tags API
  slug: postman-general-translation-tags-api
- collection_type: postman
  name: General Branches Translation API
  slug: postman-general-translation-translation-api
- collection_type: open
  name: General Translation Branches API
  slug: open-general-translation-branches-api
- collection_type: open
  name: General Translation Branches Context API
  slug: open-general-translation-context-api
- collection_type: open
  name: General Translation Branches Files API
  slug: open-general-translation-files-api
- collection_type: open
  name: General Translation Branches Jobs API
  slug: open-general-translation-jobs-api
- collection_type: open
  name: General Translation Branches Project API
  slug: open-general-translation-project-api
- collection_type: open
  name: General Translation Branches Tags API
  slug: open-general-translation-tags-api
- collection_type: open
  name: General Branches Translation API
  slug: open-general-translation-translation-api
common:
- group: commercial
  href: https://artifacts.apis.io/general-translation/plans/general-translation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/general-translation-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://generaltranslation.com/rss.xml
- group: other
  href: https://artifacts.apis.io/general-translation/overlays/general-translation-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-translation-openapi-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/general-translation/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://generaltranslation.com/en-US/docs
- group: docs
  title: ''
  type: Documentation
  url: https://generaltranslation.com/en-US/docs
- group: docs
  title: ''
  type: APIReference
  url: https://generaltranslation.com/en-US/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://generaltranslation.com/en-US/docs/cli/quickstart
- group: company
  title: ''
  type: Blog
  url: https://generaltranslation.com/en-US/blog
- group: operate
  title: ''
  type: Support
  url: https://generaltranslation.com/discord
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/generaltranslation
- group: commercial
  title: ''
  type: Pricing
  url: https://generaltranslation.com/en-US/pricing
- group: start
  title: ''
  type: SignUp
  url: https://generaltranslation.com/en-US/dashboard
- group: start
  title: ''
  type: Login
  url: https://dash.generaltranslation.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://generaltranslation.com/en-US/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://generaltranslation.com/en-US/legal/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://generaltranslation.com
- group: operate
  title: ''
  type: StatusPage
  url: https://gt-status.com
- group: build
  href: https://artifacts.apis.io/general-translation/packages/general-translation-packages.yml
  title: ''
  type: Packages
  url: packages/general-translation-packages.yml
- group: build
  href: https://artifacts.apis.io/general-translation/packages/general-translation-packages.yml
  title: ''
  type: SDKs
  url: packages/general-translation-packages.yml
- group: build
  href: https://artifacts.apis.io/general-translation/cli/general-translation-cli.yml
  title: ''
  type: CLI
  url: cli/general-translation-cli.yml
- group: agent
  href: https://artifacts.apis.io/general-translation/mcp/general-translation-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/general-translation-mcp.yml
- group: agent
  href: https://artifacts.apis.io/general-translation/llms/general-translation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/general-translation-llms.txt
- group: agent
  href: https://artifacts.apis.io/general-translation/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/general-translation/authentication/general-translation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/general-translation-authentication.yml
- group: design
  href: https://artifacts.apis.io/general-translation/conventions/general-translation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/general-translation-conventions.yml
- group: operate
  href: https://artifacts.apis.io/general-translation/rate-limits/general-translation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/general-translation-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/general-translation/errors/general-translation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/general-translation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/general-translation/lifecycle/general-translation-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/general-translation-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/general-translation/changelog/general-translation-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/general-translation-changelog.yml
- group: start
  href: https://artifacts.apis.io/general-translation/sandbox/general-translation-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/general-translation-sandbox.yml
- group: design
  href: https://artifacts.apis.io/general-translation/components/general-translation-components.yml
  title: ''
  type: Components
  url: components/general-translation-components.yml
- group: design
  href: https://artifacts.apis.io/general-translation/data-model/general-translation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/general-translation-data-model.yml
- group: design
  href: https://artifacts.apis.io/general-translation/asyncapi/general-translation-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/general-translation-webhooks.yml
- group: design
  href: https://artifacts.apis.io/general-translation/conformance/general-translation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/general-translation-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://generaltranslation.com/en-US/pricing
- group: agent
  href: https://artifacts.apis.io/general-translation/agentic-access/general-translation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/general-translation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/general-translation/security/general-translation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/general-translation-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/general-translation/well-known/general-translation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/general-translation-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/general-translation/terms/general-translation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/general-translation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/general-translation/privacy/general-translation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/general-translation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/general-translation/compliance/general-translation-compliance.yml
  title: ''
  type: Attestations
  url: compliance/general-translation-compliance.yml
- group: other
  href: https://artifacts.apis.io/general-translation/eligibility/general-translation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/general-translation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/general-translation/ai-preferences/general-translation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/general-translation-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/general-translation/data-license/general-translation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/general-translation-data-license.yml
created: '2026-07-17'
description: General Translation is an end-to-end internationalization (i18n) and localization platform for developers, backed by a16z. It combines open-source i18n libraries for React, Next.js, React Native, Node.js, and Python with an AI-powered translation API, a context platform (glossaries and translation instructions), and Locadex, an AI coding agent that internationalizes source code and opens pull requests. The public REST API (api2.gtx.dev, plus the runtime host runtime2.gtx.dev) uploads source files, queues and downloads translations, manages branches and tags, reads project and job status, and translates content at runtime. It is used by developer-first teams including Cursor, Windsurf, Ramp, Mintlify, and ClickHouse.
finops:
- has_sources: true
  method: derived
  name: General Translation Finops
  primary_unit: subscription
  service_category: ''
  slug: general-translation-finops
  template: false
image: https://avatars.githubusercontent.com/u/153253056?v=4
layout: provider
modified: '2026-10-06'
name: General Translation
nav: Providers
network: true
overview: 'General Translation publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Context API, Files API, Project API, and 2 more. Tagged areas include Company, Internationalization, Localization, Translation, and Developer Tools.


  The General Translation catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  General Translation''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 38 more developer resources.'
plans:
- name: General Translation Plans Pricing
  plan_count: 2
  slug: general-translation-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 4
  name: General Translation Rate Limits
  slug: general-translation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: General Translation API Rules
  rule_count: 70
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 7
  slug: general-translation-rules
score:
  band: exemplar
  composite: 76.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 70.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.72
  coverage:
    artifact_dirs: 43
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 67.2
    developer_ergonomics: 82.0
    discoverability: 73.2
    operational_transparency: 69.0
  previous_composite: 76.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/general-translation/general-translation-2026-07-25T215549.png
security:
- kind: authentication
  name: General Translation Authentication
  slug: general-translation-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: General Translation Domain Security
  slug: general-translation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: General Translation Trust Center
  slug: general-translation-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 3
skills:
- name: Generate translation context for a project
  slug: general-translation-generate-context
  url: https://artifacts.apis.io/general-translation/skills/general-translation-generate-context.md
- name: Translate content at runtime
  slug: general-translation-runtime-translate
  url: https://artifacts.apis.io/general-translation/skills/general-translation-runtime-translate.md
- name: Translate a project's source files
  slug: general-translation-translate-files
  url: https://artifacts.apis.io/general-translation/skills/general-translation-translate-files.md
slug: general-translation
tags:
- Company
- Internationalization
- Localization
- Translation
- Developer Tools
- Artificial Intelligence
- i18n
- SDK
- Machine Translation
website: https://generaltranslation.com
---
