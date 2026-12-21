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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 54
  human_in_the_loop: 0
  name: Eigenpal Agentic Access
  operation_count: 108
  slug: eigenpal-agentic-access
  summary_line: 108 operations · 54 acting
api_count: 1
apis:
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: Inspect runnable workflow and agent automations, their versions, triggers, and source sync state.
  name: Eigenpal Automations API
  slug: eigenpal-automations-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: Manage datasets, examples, evaluators, experiment batches, evaluator scores, and run promotion workflows.
  name: Eigenpal Evaluation API
  slug: eigenpal-evaluation-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: Upload reusable files for later run or dataset use.
  name: Eigenpal Files API
  slug: eigenpal-files-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: Authenticate and inspect the current API context.
  name: Eigenpal Metadata API
  slug: eigenpal-metadata-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: Record human review verdicts, manage corrected outputs, and monitor review health.
  name: Eigenpal Reviews API
  slug: eigenpal-reviews-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: Start, monitor, retry, review, and debug automation runs, including artifacts.
  name: Eigenpal Runs API
  slug: eigenpal-runs-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: Create and manage outbound email servers for workflow mail. Secrets are encrypted at rest and never returned.
  name: Eigenpal Email servers API
  slug: eigenpal-email-servers-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: Create and organize workflow and template folders. Deleting a folder unfiles contained workflows or templates and does not delete them.
  name: Eigenpal Folders API
  slug: eigenpal-folders-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: The Human reviews API from Eigenpal — 6 operation(s) for human reviews.
  name: Eigenpal Human reviews API
  slug: eigenpal-human-reviews-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: List text, vision, and OCR models configured for the current tenant environment. This is a catalog inventory, not a live provider health probe.
  name: Eigenpal Models API
  slug: eigenpal-models-api
- baseURL: https://studio.eigenpal.com
  baseurl_source: declared
  description: Upload, inspect, version, download, and delete tenant-scoped DOCX and XLSX templates.
  name: Eigenpal Templates API
  slug: eigenpal-templates-api
artifact_total: 24
asyncapis:
- description: ''
  name: Eigenpal Webhooks
  slug: eigenpal-webhooks
collections:
- collection_type: open
  name: Eigenpal Automations API
  slug: open-eigenpal-automations-api
- collection_type: open
  name: Eigenpal Automations Evaluation API
  slug: open-eigenpal-evaluation-api
- collection_type: open
  name: Eigenpal Automations Files API
  slug: open-eigenpal-files-api
- collection_type: open
  name: Eigenpal Automations Metadata API
  slug: open-eigenpal-metadata-api
- collection_type: open
  name: Eigenpal Automations Runs API
  slug: open-eigenpal-runs-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.eigenpal.com/blog
- group: other
  href: https://artifacts.apis.io/eigenpal/capabilities/eigenpal-capability-edges.yml
  title: Eigenpal Business Capability Map
  type: CapabilityMap
  url: capabilities/eigenpal-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eigenpal/agentic-access/eigenpal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eigenpal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/eigenpal/security/eigenpal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eigenpal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/eigenpal/authentication/eigenpal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eigenpal-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.eigenpal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.eigenpal.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.eigenpal.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.eigenpal.com/guides/first-workflow
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eigenpal
- group: company
  title: ''
  type: Website
  url: https://www.eigenpal.com/
- group: other
  title: ''
  type: X
  url: https://x.com/eigenpal
- group: build
  href: https://artifacts.apis.io/eigenpal/packages/eigenpal-packages.yml
  title: ''
  type: Packages
  url: packages/eigenpal-packages.yml
- group: build
  href: https://artifacts.apis.io/eigenpal/packages/eigenpal-packages.yml
  title: ''
  type: SDKs
  url: packages/eigenpal-packages.yml
- group: build
  href: https://artifacts.apis.io/eigenpal/cli/eigenpal-cli.yml
  title: ''
  type: CLI
  url: cli/eigenpal-cli.yml
- group: design
  href: https://artifacts.apis.io/eigenpal/conventions/eigenpal-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eigenpal-conventions.yml
- group: design
  href: https://artifacts.apis.io/eigenpal/conventions/eigenpal-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/eigenpal-conventions.yml
- group: design
  href: https://artifacts.apis.io/eigenpal/errors/eigenpal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eigenpal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eigenpal/lifecycle/eigenpal-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/eigenpal-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.eigenpal.com
- group: operate
  href: https://artifacts.apis.io/eigenpal/changelog/eigenpal-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eigenpal-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.eigenpal.com/changelog
- group: design
  href: https://artifacts.apis.io/eigenpal/conformance/eigenpal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eigenpal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eigenpal/mcp/eigenpal-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/eigenpal-mcp.yml
- group: other
  href: https://artifacts.apis.io/eigenpal/overlays/eigenpal-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/eigenpal-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/eigenpal/data-model/eigenpal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eigenpal-data-model.yml
- group: design
  href: https://artifacts.apis.io/eigenpal/asyncapi/eigenpal-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/eigenpal-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/eigenpal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/eigenpal/llms/eigenpal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eigenpal-llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eigenpal/docx-template-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eigenpal/docx-editor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eigenpal/docx-editor-mcp-app
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eigenpal/cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/eigenpal/automations
created: '2026-07-17'
description: EigenPal is an AI document-automation platform that replaces manual document reading and data entry for enterprises. Teams build directed graphs of typed steps (workflows) or Git-backed agents that parse, extract, classify, transform, and route data from messy scans, handwritten forms, invoices, KYC documents, claims, shipping forms, contracts, and receipts. Workflows are authored as plain files, evaluated against datasets with automated scoring before going live, and deployed on-prem or in the cloud. A public REST API, TypeScript and Python SDKs, and a CLI let developers start and monitor runs, manage files and datasets, collect human reviews, run evaluation experiments, and receive signed run-lifecycle webhooks.
image: https://www.eigenpal.com/og-image.png
layout: provider
modified: '2026-10-06'
name: Eigenpal
nav: Providers
network: true
overview: 'Eigenpal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Automations API, Evaluation API, Files API, and 8 more. Tagged areas include Company, Document Processing, Artificial Intelligence, Workflow Automation, and Machine Learning.


  The Eigenpal catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Eigenpal''s developer surface includes engineering blog, authentication, documentation, API reference, getting-started guide, CLI, changelog, and 27 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Eigenpal API Rules
  rule_count: 71
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 13
  slug: eigenpal-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.99
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 71.7
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 44.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/eigenpal/eigenpal-2026-07-25T213002.png
security:
- kind: authentication
  name: Eigenpal Authentication
  slug: eigenpal-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Eigenpal Domain Security
  slug: eigenpal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Evaluate an EigenPal automation (eval-first)
  slug: eigenpal-evaluate-an-automation
- name: Review production runs and feed fixes back
  slug: eigenpal-review-and-improve-runs
- name: Run an EigenPal workflow on a document
  slug: eigenpal-run-a-workflow
slug: eigenpal
tags:
- Company
- Document Processing
- Artificial Intelligence
- Workflow Automation
- Machine Learning
- Data Extraction
- OCR
- Developer Tools
- Enterprise
website: https://www.eigenpal.com/
---
