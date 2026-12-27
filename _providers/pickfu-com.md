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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 1
  name: PickFu Agentic Access
  operation_count: 50
  slug: pickfu-com-agentic-access
  summary_line: 50 operations · 22 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.pickfu.com/v1
  baseurl_source: declared
  description: The Api Keys API from PickFu — 2 operation(s) for api keys.
  name: PickFu Api Keys API
  slug: pickfu-com-api-keys-api
- baseURL: https://api.pickfu.com/v1
  baseurl_source: declared
  description: Search the PickFu help center for articles and guides.
  name: PickFu Help API
  slug: pickfu-com-help-api
- baseURL: https://api.pickfu.com/v1
  baseurl_source: declared
  description: Generate images from text prompts and upload media files to the PickFu CDN.
  name: PickFu Media API
  slug: pickfu-com-media-api
- baseURL: https://api.pickfu.com/v1
  baseurl_source: declared
  description: Discover and retrieve step-by-step research playbooks. Each playbook is a structured sequence of polls designed for a specific research goal.
  name: PickFu Playbooks API
  slug: pickfu-com-playbooks-api
- baseURL: https://api.pickfu.com/v1
  baseurl_source: declared
  description: Organize surveys into projects. Projects group related surveys and can be bookmarked or archived.
  name: PickFu Projects API
  slug: pickfu-com-projects-api
- baseURL: https://api.pickfu.com/v1
  baseurl_source: declared
  description: Retrieve individual responses (answers) for a survey, with pagination and per-question filtering.
  name: PickFu Responses API
  slug: pickfu-com-responses-api
- baseURL: https://api.pickfu.com/v1
  baseurl_source: declared
  description: Search completed surveys in your enrolled team account by meaning and answer evidence.
  name: PickFu Semantic Search API
  slug: pickfu-com-semantic-search-api
- baseURL: https://api.pickfu.com/v1
  baseurl_source: declared
  description: Create, retrieve, update, and publish surveys. Surveys are the core resource — each contains one or more questions with answer options.
  name: PickFu Surveys API
  slug: pickfu-com-surveys-api
- baseURL: https://api.pickfu.com/v1
  baseurl_source: declared
  description: Organize surveys with tags. Tags are scoped to your team/account.
  name: PickFu Tags API
  slug: pickfu-com-tags-api
- baseURL: https://api.pickfu.com/v1
  baseurl_source: declared
  description: The Templates API from PickFu — 2 operation(s) for templates.
  name: PickFu Templates API
  slug: pickfu-com-templates-api
- baseURL: https://api.pickfu.com/v1
  baseurl_source: declared
  description: Audience targeting and reporting traits used to reach specific demographics and segment survey results.
  name: PickFu Traits API
  slug: pickfu-com-traits-api
- baseURL: https://api.pickfu.com/v1
  baseurl_source: declared
  description: The Users API from PickFu — 1 operation(s) for users.
  name: PickFu Users API
  slug: pickfu-com-users-api
artifact_total: 25
asyncapis:
- description: ''
  name: Pickfu Com Webhooks
  slug: pickfu-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/pickfu-com/capabilities/pickfu-com-capability-edges.yml
  title: PickFu Business Capability Map
  type: CapabilityMap
  url: capabilities/pickfu-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pickfu-com/agentic-access/pickfu-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pickfu-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pickfu-com/plans/pickfu-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pickfu-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pickfu-com/rules/pickfu-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pickfu-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pickfu-com/vocabulary/pickfu-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pickfu-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pickfu-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pickfu-com/asyncapi/pickfu-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pickfu-com-webhooks.yml
- group: build
  href: https://artifacts.apis.io/pickfu-com/cli/pickfu-com-cli.yml
  title: ''
  type: CLI
  url: cli/pickfu-com-cli.yml
- group: design
  href: https://artifacts.apis.io/pickfu-com/conventions/pickfu-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pickfu-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pickfu-com/authentication/pickfu-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pickfu-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pickfu-com/errors/pickfu-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pickfu-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pickfu-com/conformance/pickfu-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pickfu-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pickfu-com/llms/pickfu-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pickfu-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pickfu-com/well-known/pickfu-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pickfu-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pickfu-com/hosts/pickfu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pickfu-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pickfu-com/vendors/pickfu-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pickfu-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pickfu.com/
- group: start
  title: ''
  type: SignUp
  url: https://auth.pickfu.com/sign-up?state=eyJwcm92aWRlciI6ImF1dGhraXQiLCJyZWRpcmVjdCI6Ii9ob21lIiwic2NyZWVuSGludCI6InNpZ24taW4ifQ&redirect_uri=https%3A%2F%2Fapp.pickfu.com%2Fusers%2Fauth%2Fwos%2Fcallback&authorization_session_id=01M7XY3V5M10Y58T0SB63WYRFM
- group: auth
  title: ''
  type: Security
  url: https://www.pickfu.com/policies/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pickfu
- group: auth
  href: https://artifacts.apis.io/pickfu-com/security/pickfu-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pickfu-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pickfu-com/security/pickfu-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pickfu-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pickfu-com/security/pickfu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pickfu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pickfu.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.pickfu.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://www.pickfu.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.pickfu.com/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pickfu.com/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://www.pickfu.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.pickfu.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pickfu.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pickfu.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pickfu.com/privacy
created: '2026-11-20'
description: PickFu is a consumer research platform that connects businesses with real people to gather quick, actionable feedback on products, designs, copy, and more. Founded in 2008, the service offers synthetic and real audience panels, AI‑enhanced insights, and a range of integrations for marketers, developers, and product teams. Over 3 million responses have been collected across e‑commerce, gaming, publishing, and marketing sectors, helping thousands of customers make data‑driven decisions.
image: https://www.pickfu.com/og-default.png
layout: provider
modified: '2026-11-20'
name: PickFu
nav: Providers
network: true
overview: 'PickFu publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Api Keys API, Help API, Media API, and 9 more. Tagged areas include Consumer Research, Marketing, Artificial Intelligence, Surveys, and Real People.


  The PickFu catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PickFu''s developer surface includes CLI, authentication, signup flow, documentation, API reference, getting-started guide, support, and 26 more developer resources.'
plans:
- name: PickFu Plans Pricing
  plan_count: 3
  slug: pickfu-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: PickFu API Rules
  rule_count: 60
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 12
  slug: pickfu-com-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 58.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.51
  coverage:
    artifact_dirs: 25
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 60.1
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: PickFu Authentication
  slug: pickfu-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PickFu Domain Security
  slug: pickfu-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PickFu Vulnerability Disclosure
  slug: pickfu-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: PickFu Trust Center
  slug: pickfu-com-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: pickfu-com-manage-projects
  slug: pickfu-com-manage-projects
  url: https://artifacts.apis.io/pickfu-com/skills/pickfu-com-manage-projects.md
- name: pickfu-com-manage-survey-responses
  slug: pickfu-com-manage-survey-responses
  url: https://artifacts.apis.io/pickfu-com/skills/pickfu-com-manage-survey-responses.md
- name: pickfu-com-manage-tags
  slug: pickfu-com-manage-tags
  url: https://artifacts.apis.io/pickfu-com/skills/pickfu-com-manage-tags.md
- name: pickfu-com-media-generation-workflow
  slug: pickfu-com-media-generation-workflow
  url: https://artifacts.apis.io/pickfu-com/skills/pickfu-com-media-generation-workflow.md
- name: pickfu-com-publish-survey
  slug: pickfu-com-publish-survey
  url: https://artifacts.apis.io/pickfu-com/skills/pickfu-com-publish-survey.md
slug: pickfu-com
tags:
- Consumer Research
- Marketing
- Artificial Intelligence
- Surveys
- Real People
website: https://pickfu.com/
---
