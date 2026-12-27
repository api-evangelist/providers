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
  band: agent-aware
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 2
  name: Pterodactyl Agentic Access
  operation_count: 33
  slug: pterodactyl-agentic-access
  summary_line: 33 operations · 13 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: The Admin API from Pterodactyl — 17 operation(s) for admin.
  name: Pterodactyl Admin API
  phrasing_intents:
  - id: get_api_admin_extensions
    intent: List installed admin extensions
    question: Which extensions are installed on the Pterodactyl panel?
  - id: post_api_admin_extensions
    intent: Install an admin extension
    question: How do I install a new extension on the admin panel?
  - id: delete_api_admin_extensions_architecto
    intent: Remove the Architecto extension
    question: How do I remove the Architecto extension from the admin panel?
  - id: post_api_admin_extensions_architecto_disable
    intent: Disable the Architecto extension
    question: Can I disable the Architecto extension without uninstalling it?
  - id: post_api_admin_extensions_architecto_enable
    intent: Enable the Architecto extension
    question: How do I re-enable the Architecto extension?
  - id: get_api_admin_extensions_architecto_settings
    intent: Get Architecto extension settings
    question: What settings does the Architecto extension use?
  - id: patch_api_admin_extensions_architecto_settings
    intent: Update Architecto extension settings
    question: How do I change the settings of the Architecto extension?
  - id: get_api_admin_languages
    intent: List admin languages
    question: Which languages are available in the admin panel?
  phrasing_ops: 24
  slug: pterodactyl-admin-api
- description: The Application API from Pterodactyl — 1 operation(s) for application.
  name: Pterodactyl Application API
  phrasing_intents:
  - id: get_api_application_users
    intent: List application users
    question: Which users have access to the Pterodactyl application?
  phrasing_ops: 1
  slug: pterodactyl-application-api
- description: The Client API from Pterodactyl — 1 operation(s) for client.
  name: Pterodactyl Client API
  phrasing_intents:
  - id: get_api_client
    intent: Get my client account details
    question: How do I see the details of my Pterodactyl client account?
  phrasing_ops: 1
  slug: pterodactyl-client-api
- description: The Gpg API from Pterodactyl — 1 operation(s) for gpg.
  name: Pterodactyl Gpg API
  phrasing_intents:
  - id: get_gpg
    intent: Get the GPG key for Pterodactyl
    question: Where do I get the Pterodactyl GPG key?
  phrasing_ops: 1
  slug: pterodactyl-gpg-api
- description: The Installer API from Pterodactyl — 1 operation(s) for installer.
  name: Pterodactyl Installer API
  phrasing_intents:
  - id: get_installer
    intent: Check the Pterodactyl installer status
    question: Is the Pterodactyl installer still running?
  phrasing_ops: 1
  slug: pterodactyl-installer-api
- description: The Pterodactyl API API from Pterodactyl — 1 operation(s) for pterodactyl api.
  name: Pterodactyl Pterodactyl API
  phrasing_intents:
  - id: get
    intent: Get the Pterodactyl API root
    question: What does the Pterodactyl API root return?
  phrasing_ops: 1
  slug: pterodactyl-pterodactyl-api-api
- description: The Pterodactyl API from Pterodactyl — 3 operation(s) for pterodactyl.
  name: Pterodactyl Pterodactyl API
  phrasing_intents:
  - id: get_pterodactyl_panel_releases_download_downloadid_panel_tar_gz
    intent: Download a specific Pterodactyl panel release
    question: Where do I download a specific version of the Pterodactyl panel?
  - id: get_pterodactyl_panel_releases_latest_download_panel_tar_gz
    intent: Download the latest Pterodactyl panel release
    question: What is the latest Pterodactyl panel release?
  - id: get_pterodactyl_wings_releases_latest_download_wings_linux
    intent: Download the latest Wings Linux binary
    question: Where do I download the latest Wings Linux binary?
  phrasing_ops: 3
  slug: pterodactyl-pterodactyl-api
- description: The Setup 22 API from Pterodactyl — 1 operation(s) for setup 22.
  name: Pterodactyl Setup 22 API
  phrasing_intents:
  - id: get_setup_22_x
    intent: Check the setup 22.x endpoint
    question: Is there a setup 22.x endpoint I can ping?
  phrasing_ops: 1
  slug: pterodactyl-setup-22-api
artifact_total: 20
common:
- group: agent
  href: https://artifacts.apis.io/pterodactyl/agentic-access/pterodactyl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pterodactyl-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pterodactyl/rules/pterodactyl-rules.yml
  title: ''
  type: Spectral
  url: rules/pterodactyl-rules.yml
- group: design
  href: https://artifacts.apis.io/pterodactyl/json-ld/pterodactyl-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pterodactyl-context.jsonld
- group: design
  href: https://artifacts.apis.io/pterodactyl/vocabulary/pterodactyl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pterodactyl-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pterodactyl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pterodactyl/data-model/pterodactyl-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pterodactyl-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pterodactyl/changelog/pterodactyl-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pterodactyl-changelog.yml
- group: auth
  href: https://artifacts.apis.io/pterodactyl/authentication/pterodactyl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pterodactyl-authentication.yml
- group: design
  href: https://artifacts.apis.io/pterodactyl/conformance/pterodactyl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pterodactyl-conformance.yml
- group: other
  href: https://artifacts.apis.io/pterodactyl/overlays/pterodactyl-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pterodactyl-openapi-generated-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/pterodactyl/llms/pterodactyl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pterodactyl-llms.txt
- group: other
  href: https://artifacts.apis.io/pterodactyl/hosts/pterodactyl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pterodactyl-hosts.yml
- group: other
  href: https://artifacts.apis.io/pterodactyl/vendors/pterodactyl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pterodactyl-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/pterodactyl/panel/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/pterodactyl/panel/releases
- group: auth
  href: https://artifacts.apis.io/pterodactyl/security/pterodactyl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pterodactyl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pterodactyl.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pterodactyl.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pterodactyl.io/v2/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pterodactyl.io/v2/panel/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://eggs.pterodactyl.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pterodactyl
created: '2026-10-28'
description: Pterodactyl is a free, open‑source game server management panel built with PHP, React, and Go. It runs every game server in an isolated Docker container, providing a web‑based control panel, a daemon called Wings, and a RESTful API. The platform offers extensive documentation, including getting‑started guides, an API reference, and community‑contributed server templates via the Eggs portal.
image: https://pterodactyl.io/favicon.svg?v=4
json_schemas:
- name: GetApiAdminExtensionsArchitectoSettingsResponse
  property_count: 2
  slug: pterodactyl-get-api-admin-extensions-architecto-settings-response
- name: GetApiAdminExtensionsResponse
  property_count: 2
  slug: pterodactyl-get-api-admin-extensions-response
- name: GetApiApplicationUsersResponse
  property_count: 3
  slug: pterodactyl-get-api-application-users-response
- name: PostApiAdminExtensionsArchitectoDisableResponse
  property_count: 1
  slug: pterodactyl-post-api-admin-extensions-architecto-disable-response
- name: PostApiAdminExtensionsArchitectoEnableResponse
  property_count: 1
  slug: pterodactyl-post-api-admin-extensions-architecto-enable-response
- name: PostApiAdminExtensionsResponse
  property_count: 1
  slug: pterodactyl-post-api-admin-extensions-response
jsonld:
- class_count: 16
  name: Pterodactyl Context
  property_count: 32
  slug: pterodactyl-context
layout: provider
modified: '2026-10-28'
name: Pterodactyl
nav: Providers
network: true
overview: 'Pterodactyl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Admin API, Application API, Client API, and 5 more. Tagged areas include Company, Game Server, Open Source, and Docker.


  The Pterodactyl catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pterodactyl''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, and 17 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Pterodactyl API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: pterodactyl-rules
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.37
  coverage:
    artifact_dirs: 30
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 26.9
    developer_ergonomics: 55.1
    discoverability: 55.4
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 9
      marker_coverage: 100.0
      total: 9
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pterodactyl/pterodactyl-2026-11-03T141706.png
security:
- kind: authentication
  name: Pterodactyl Authentication
  slug: pterodactyl-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pterodactyl Domain Security
  slug: pterodactyl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: admin-extensions
  slug: pterodactyl-admin-extensions
  url: https://artifacts.apis.io/pterodactyl/skills/pterodactyl-admin-extensions.md
slug: pterodactyl
tags:
- Company
- Game Server
- Open Source
- Docker
website: https://pterodactyl.io/
---
