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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 54
  human_in_the_loop: 2
  name: Tuqo Agentic Access
  operation_count: 80
  slug: tuqo-ru-agentic-access
  summary_line: 80 operations · 54 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.tuqo.ru
  baseurl_source: declared
  description: 'Gated access to a site: password, email code, channel subscribers; access expiry, opens limit, login screen branding.'
  name: Tuqo Access API
  slug: tuqo-ru-access-api
- baseURL: https://api.tuqo.ru
  baseurl_source: declared
  description: Auto-reply to form submitters and lead magnet (delivery files, delivery page design).
  name: Tuqo Autoreply API
  slug: tuqo-ru-autoreply-api
- baseURL: https://api.tuqo.ru
  baseurl_source: declared
  description: 'Manifest deploy: check for missing blobs, upload blobs one by one, assemble a deploy from blobs (for heavy media sites and the CLI).'
  name: Tuqo Blobs API
  slug: tuqo-ru-blobs-api
- baseURL: https://api.tuqo.ru
  baseurl_source: declared
  description: 'Content editor: edit page fields on Start or higher, and collection records on Pro or higher, then publish the draft'
  name: Tuqo Content API
  slug: tuqo-ru-content-api
- baseURL: https://api.tuqo.ru
  baseurl_source: declared
  description: 'Publishing: archive, file set, status, activation and rollback, preview link.'
  name: Tuqo Deploys API
  slug: tuqo-ru-deploys-api
- baseURL: https://api.tuqo.ru
  baseurl_source: declared
  description: Custom domains with ownership verification and automatic SSL.
  name: Tuqo Domains API
  slug: tuqo-ru-domains-api
- baseURL: https://api.tuqo.ru
  baseurl_source: declared
  description: Form submissions from static forms (the site's `form_endpoint`).
  name: Tuqo Forms API
  slug: tuqo-ru-forms-api
- baseURL: https://api.tuqo.ru
  baseurl_source: declared
  description: 'Git CD: connect a repository, manual deploy, webhook.'
  name: Tuqo Git API
  slug: tuqo-ru-git-api
- baseURL: https://api.tuqo.ru
  baseurl_source: declared
  description: 'Member registration mode: members, moderation, settings, login screen consents.'
  name: Tuqo Members API
  slug: tuqo-ru-members-api
- baseURL: https://api.tuqo.ru
  baseurl_source: declared
  description: Sites of the project.
  name: Tuqo Sites API
  slug: tuqo-ru-sites-api
- baseURL: https://api.tuqo.ru
  baseurl_source: declared
  description: Server-side analytics of site traffic.
  name: Tuqo Stats API
  slug: tuqo-ru-stats-api
- baseURL: https://api.tuqo.ru
  baseurl_source: declared
  description: Site trash and restore.
  name: Tuqo Trash API
  slug: tuqo-ru-trash-api
- baseURL: https://api.tuqo.ru
  baseurl_source: declared
  description: Check the API key and its project.
  name: Tuqo Whoami API
  slug: tuqo-ru-whoami-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/tuqo-ru/capabilities/tuqo-ru-capability-edges.yml
  title: Tuqo Business Capability Map
  type: CapabilityMap
  url: capabilities/tuqo-ru-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tuqo-ru/agentic-access/tuqo-ru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tuqo-ru-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tuqo-ru/plans/tuqo-ru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tuqo-ru-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tuqo-ru/rules/tuqo-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/tuqo-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/tuqo-ru/json-ld/tuqo-ru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tuqo-ru-context.jsonld
- group: design
  href: https://artifacts.apis.io/tuqo-ru/vocabulary/tuqo-ru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tuqo-ru-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tuqo-ru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tuqo-ru/data-model/tuqo-ru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tuqo-ru-data-model.yml
- group: build
  href: https://artifacts.apis.io/tuqo-ru/cli/tuqo-ru-cli.yml
  title: ''
  type: CLI
  url: cli/tuqo-ru-cli.yml
- group: operate
  href: https://artifacts.apis.io/tuqo-ru/changelog/tuqo-ru-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tuqo-ru-changelog.yml
- group: auth
  href: https://artifacts.apis.io/tuqo-ru/security/tuqo-ru-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tuqo-ru-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/tuqo-ru/errors/tuqo-ru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tuqo-ru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tuqo-ru/conformance/tuqo-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tuqo-ru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tuqo-ru/llms/tuqo-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tuqo-ru-llms.txt
- group: auth
  href: https://artifacts.apis.io/tuqo-ru/well-known/tuqo-ru-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tuqo-ru-security.txt
- group: agent
  href: https://artifacts.apis.io/tuqo-ru/well-known/tuqo-ru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tuqo-ru-well-known.yml
- group: other
  href: https://artifacts.apis.io/tuqo-ru/hosts/tuqo-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tuqo-ru-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.tuqo.ru</code
- group: auth
  href: https://artifacts.apis.io/tuqo-ru/authentication/tuqo-ru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tuqo-ru-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tuqo-ru/security/tuqo-ru-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tuqo-ru-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tuqo-ru/security/tuqo-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tuqo-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tuqo.ru/
- group: docs
  title: ''
  type: Documentation
  url: https://tuqo.ru/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://tuqo.ru/pricing/
- group: company
  title: ''
  type: Blog
  url: https://tuqo.ru/hosting/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://tuqo.ru/changelog/
- group: operate
  title: ''
  type: Support
  url: https://tuqo.ru/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tuqo.ru/legal/privacy/
created: '2026-11-27'
description: Tuqo is a platform that enables rapid deployment of static websites within seconds, offering free SSL, built‑in forms, and MCP (Machine‑Controlled Publishing). It integrates AI tools such as Claude, ChatGPT, and Gemini to assist content creation, and provides a visual editor, content redactor, and analytics without cookies. The service supports custom domains, password‑protected access, and a CLI for automated deployments, targeting developers, studios, and businesses seeking fast, secure site hosting.
image: https://tuqo.ru/og.png
json_schemas:
- name: Deploy
  property_count: 27
  slug: tuqo-ru-deploy
- name: Domain
  property_count: 15
  slug: tuqo-ru-domain
- name: GitConfigInput
  property_count: 8
  slug: tuqo-ru-git-config-input
- name: SiteGit
  property_count: 14
  slug: tuqo-ru-site-git
- name: Site
  property_count: 33
  slug: tuqo-ru-site
- name: Whoami
  property_count: 5
  slug: tuqo-ru-whoami
jsonld:
- class_count: 98
  name: Tuqo Ru Context
  property_count: 287
  slug: tuqo-ru-context
layout: provider
modified: '2026-11-27'
name: Tuqo
nav: Providers
network: true
overview: 'Tuqo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Access API, Autoreply API, Blobs API, and 10 more. Tagged areas include Hosting, Static Sites, AI Integration, Forms, and Deployment.


  The Tuqo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tuqo''s developer surface includes CLI, changelog, authentication, documentation, pricing, engineering blog, support, and 21 more developer resources.'
plans:
- name: Tuqo Plans Pricing
  plan_count: 6
  slug: tuqo-ru-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Tuqo API Rules
  rule_count: 73
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 13
  slug: tuqo-ru-rules
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.37
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 87.6
    developer_ergonomics: 43.6
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tuqo Authentication
  slug: tuqo-ru-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tuqo Domain Security
  slug: tuqo-ru-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Tuqo Vulnerability Disclosure
  slug: tuqo-ru-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: tuqo-ru-create-and-enable-site
  slug: tuqo-ru-create-and-enable-site
  url: https://artifacts.apis.io/tuqo-ru/skills/tuqo-ru-create-and-enable-site.md
- name: tuqo-ru-manage-site-access-emails
  slug: tuqo-ru-manage-site-access-emails
  url: https://artifacts.apis.io/tuqo-ru/skills/tuqo-ru-manage-site-access-emails.md
- name: tuqo-ru-publish-content
  slug: tuqo-ru-publish-content
  url: https://artifacts.apis.io/tuqo-ru/skills/tuqo-ru-publish-content.md
slug: tuqo-ru
tags:
- Hosting
- Static Sites
- AI Integration
- Forms
- Deployment
website: https://tuqo.ru/
---
