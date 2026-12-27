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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 4
  name: ayhire-com Agentic Access
  operation_count: 94
  slug: ayhire-com-agentic-access
  summary_line: 94 operations · 55 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://ayhire.com
  baseurl_source: declared
  description: Who is calling, this hour's usage, and revoking the key in use.
  name: ayhire-com Account API
  phrasing_intents:
  - id: revokeKey
    intent: Revoke the key making this request
    question: How do I revoke the API key I'm using right now?
  - id: whoami
    intent: Show which account an API key belongs to
    question: Which Ayhire account does my current API key belong to?
  - id: getUsage
    intent: Show this hour's analyses and availability checks
    question: How many analyses and availability checks have I run this hour?
  phrasing_ops: 3
  slug: ayhire-com-account-api
- baseURL: https://ayhire.com
  baseurl_source: declared
  description: 'A company''s public engineering ecosystem: its official GitHub organizations by reciprocal evidence, their public members and contributors, the people LinkedIn reports there, and identity matches for r'
  name: ayhire-com Company maps API
  phrasing_intents:
  - id: listCompanyMaps
    intent: List company maps
    question: Which company maps exist in my workspace?
  - id: startCompanyMap
    intent: Start or resume a company map
    question: How do I start a company map for a company's domain?
  - id: resolveCompany
    intent: Find a company's GitHub organizations
    question: Which GitHub organizations belong to a company?
  - id: getCompanyMap
    intent: Get a company map's status
    question: What is the status of a company map?
  - id: reviewIdentityMatch
    intent: Confirm or reject an identity match
    question: How do I confirm a GitHub and LinkedIn profile are the same person?
  phrasing_ops: 5
  slug: ayhire-com-company-maps-api
- baseURL: https://ayhire.com
  baseurl_source: declared
  description: Workspace webhooks and the workspace's ATS.
  name: ayhire-com Integrations API
  phrasing_intents:
  - id: getAts
    intent: Get the connected applicant tracking system
    question: Which ATS is my workspace connected to?
  - id: connectAts
    intent: Connect an applicant tracking system
    question: How do I connect my ATS so job data syncs?
  - id: updateAts
    intent: Change how people go to the ATS
    question: Can I make shortlisted people get sent to the ATS automatically?
  - id: disconnectAts
    intent: Disconnect the applicant tracking system
    question: How do I disconnect the ATS so no more job data syncs?
  - id: listAtsJobs
    intent: List the ATS's open jobs
    question: What jobs are open in my connected ATS?
  - id: listWebhooks
    intent: List the workspace's webhooks
    question: Which webhooks are set up for my workspace?
  - id: createWebhook
    intent: Add a webhook
    question: How do I get notified when a candidate is shortlisted?
  - id: updateWebhook
    intent: Change a webhook
    question: Can I pause a webhook without deleting it?
  phrasing_ops: 13
  slug: ayhire-com-integrations-api
- baseURL: https://ayhire.com
  baseurl_source: declared
  description: Analyze developers from their public GitHub work, search the people AyHire has analyzed, and find the people behind repos.
  name: ayhire-com People API
  phrasing_intents:
  - id: analyzeGithubUser
    intent: Score one developer's GitHub work
    question: How do I score a developer's GitHub profile on four counts?
  - id: analyzeGithubUsers
    intent: Score up to 25 developers at once
    question: Can I bulk score a list of developers' GitHub work?
  - id: listCandidates
    intent: List analyzed developers
    question: Who are the developers AyHire has analyzed, newest first?
  - id: getCandidate
    intent: Get one analyzed developer and their repos
    question: What did AyHire score for a specific developer?
  - id: enrichPerson
    intent: Find a developer's email and availability
    question: Is this developer open to work and where can I contact them?
  - id: getPerson
    intent: Get everything saved about a developer
    question: What does AyHire have saved about a particular developer?
  - id: getPersonEvidence
    intent: Check a claim about a developer with live evidence
    question: Can I check a claim about a developer against their live GitHub profile?
  - id: getRepositoryKnowledge
    intent: Read a public repo's generated wiki
    question: What does a public GitHub repo's generated wiki say about it?
  phrasing_ops: 11
  slug: ayhire-com-people-api
- baseURL: https://ayhire.com
  baseurl_source: declared
  description: Paid research jobs an agent can start, resume, check and cancel, within a budget declared up front.
  name: ayhire-com Research API
  phrasing_intents:
  - id: estimateResearch
    intent: Estimate a research job's cost and steps
    question: How much would a research job on a company cost and what steps would it take?
  - id: listResearchJobs
    intent: List recent research jobs
    question: What research jobs have I run recently?
  - id: startResearchJob
    intent: Start or resume a research job
    question: How do I start a research job on a company?
  - id: getResearchJob
    intent: Check a research job's status
    question: Has my research job finished and how much did it cost?
  - id: cancelResearchJob
    intent: Stop a research job
    question: How do I stop a research job that is still running?
  phrasing_ops: 5
  slug: ayhire-com-research-api
- baseURL: https://ayhire.com
  baseurl_source: declared
  description: 'Open positions: their criteria, their searches, the people in them and your decisions.'
  name: ayhire-com Roles API
  phrasing_intents:
  - id: getImport
    intent: Get an import's rows and counts
    question: How many rows did an import filter down to?
  - id: cancelImport
    intent: Stop an import
    question: Can I stop an import that is still running?
  - id: exportImport
    intent: Export an import's rows as CSV
    question: Can I download every row of an import as a CSV file?
  - id: resolveImportRow
    intent: Say who an import row refers to
    question: How do I identify which person a row in a role import refers to?
  - id: runImport
    intent: Run an import step by step
    question: How do I confirm an import and start it running?
  - id: listRoles
    intent: List my roles
    question: Which roles do I have set up?
  - id: createRole
    intent: Create a role
    question: How do I add a new role with AyHire's suggested criteria?
  - id: parseRoleSentence
    intent: Parse a sentence into a role
    question: Can I turn a job description sentence into a role title and search?
  phrasing_ops: 38
  slug: ayhire-com-roles-api
- baseURL: https://ayhire.com
  baseurl_source: declared
  description: People a workspace wants to hear about, and what changed.
  name: ayhire-com Watching API
  phrasing_intents:
  - id: listActivity
    intent: List watch activity changes
    question: Who has new matches or changed availability in my watches?
  - id: addSuggestionToRole
    intent: Add a person to a role from a fit suggestion
    question: How do I add someone a may-fit suggestion to their role?
  - id: getEmailAlerts
    intent: Get watch alert email settings
    question: Which email address receive watch change alerts?
  - id: setEmailAlerts
    intent: Set watch alert email address
    question: How do I choose which email gets watch change alerts?
  - id: listWatches
    intent: List everyone the workspace watches
    question: Who is my workspace currently watching?
  - id: getWatch
    intent: Get one watched person
    question: What rules and latest change does one watched person have?
  - id: watchPerson
    intent: Watch someone or change what a watch is for
    question: How do I start watching a GitHub user?
  - id: unwatchPerson
    intent: Stop watching someone
    question: How do I stop watching a GitHub user?
  phrasing_ops: 8
  slug: ayhire-com-watching-api
- baseURL: https://ayhire.com
  baseurl_source: declared
  description: One workspace per company you hire for, shared with that company's team.
  name: ayhire-com Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List my workspaces
    question: Which workspaces do I belong to?
  - id: createWorkspace
    intent: Create a workspace
    question: How do I create a new workspace?
  - id: switchWorkspace
    intent: Switch to a workspace
    question: How do I switch my current workspace?
  - id: updateWorkspace
    intent: Rename or change a workspace
    question: How do I rename a workspace?
  - id: inviteToWorkspace
    intent: Invite someone to a workspace
    question: How do I invite a colleague to a workspace?
  - id: cancelInvite
    intent: Cancel an open workspace invite
    question: How do I cancel an invite that hasn't been accepted?
  - id: getWorkspaceLogo
    intent: Get a workspace's logo
    question: What logo is set on a workspace?
  - id: uploadWorkspaceLogo
    intent: Upload a workspace logo
    question: How do I upload a company logo to a workspace?
  phrasing_ops: 11
  slug: ayhire-com-workspaces-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/ayhire-com/capabilities/ayhire-com-capability-edges.yml
  title: ayhire-com Business Capability Map
  type: CapabilityMap
  url: capabilities/ayhire-com-capability-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ayhire.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://ayhire.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/ayhire-com/agentic-access/ayhire-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ayhire-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ayhire-com/plans/ayhire-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ayhire-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ayhire-com/rules/ayhire-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ayhire-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ayhire-com/json-ld/ayhire-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ayhire-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ayhire-com/vocabulary/ayhire-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ayhire-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ayhire-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ayhire-com/data-model/ayhire-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ayhire-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ayhire-com/authentication/ayhire-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ayhire-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ayhire-com/errors/ayhire-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ayhire-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ayhire-com/conformance/ayhire-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ayhire-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ayhire-com/llms/ayhire-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ayhire-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ayhire-com/well-known/ayhire-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ayhire-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ayhire-com/hosts/ayhire-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ayhire-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ayhire-com/vendors/ayhire-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ayhire-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://ayhire.com/auth/sign-in
- group: auth
  href: https://artifacts.apis.io/ayhire-com/security/ayhire-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ayhire-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ayhire.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://ayhire.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ayhire.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ayhire.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://ayhire.com/blog
- group: commercial
  href: https://artifacts.apis.io/ayhire-com/terms/ayhire-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ayhire-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ayhire-com/privacy/ayhire-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ayhire-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ayhire-com/eligibility/ayhire-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ayhire-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ayhire-com/data-license/ayhire-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ayhire-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://ayhire.com/openapi.json
  - status: 401
    url: https://ayhire.com/mcp
  - status: 200
    url: https://ayhire.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: AyHire is a platform that helps hiring managers find and evaluate software engineers by analyzing their public GitHub activity. It generates concise candidate summaries, explains why each engineer matches the role, and provides links to supporting evidence from their repositories. The service aims to reduce bias and speed up the recruitment process by surfacing real work and open‑source contributions.
finops:
- has_sources: true
  method: derived
  name: ayhire-com Finops
  primary_unit: ''
  service_category: ''
  slug: ayhire-com-finops
  template: true
image: https://ayhire.com/opengraph-image.png?opengraph-image.3zztm47x1_hxh.png
json_schemas:
- name: AtsConnection
  property_count: 10
  slug: ayhire-com-ats-connection
- name: OutcomeEvent
  property_count: 18
  slug: ayhire-com-outcome-event
- name: RepositoryKnowledge
  property_count: 23
  slug: ayhire-com-repository-knowledge
- name: RoleFunnel
  property_count: 11
  slug: ayhire-com-role-funnel
- name: RolePerson
  property_count: 16
  slug: ayhire-com-role-person
- name: ScrapedCandidate
  property_count: 16
  slug: ayhire-com-scraped-candidate
- name: Watch
  property_count: 11
  slug: ayhire-com-watch
- name: WebhookDelivery
  property_count: 12
  slug: ayhire-com-webhook-delivery
- name: Webhook
  property_count: 12
  slug: ayhire-com-webhook
- name: Workspace
  property_count: 9
  slug: ayhire-com-workspace
jsonld:
- class_count: 25
  name: Ayhire Com Context
  property_count: 160
  slug: ayhire-com-context
layout: provider
modified: '2026-10-30'
name: ayhire-com
nav: Providers
network: true
overview: 'ayhire-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Company maps API, Integrations API, and 5 more. Tagged areas include Company, Hiring, Developer Tools, Recruiting, and Open Source.


  The ayhire-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ayhire-com''s developer surface includes documentation, API reference, authentication, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: ayhire-com Plans Pricing
  plan_count: 4
  slug: ayhire-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: ayhire-com API Rules
  rule_count: 68
  severity_counts:
    error: 54
    hint: 0
    info: 5
    warn: 9
  slug: ayhire-com-rules
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 52.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.72
  coverage:
    artifact_dirs: 37
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/ayhire-com/ayhire-com-2026-11-03T121451.png
security:
- kind: authentication
  name: ayhire-com Authentication
  slug: ayhire-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ayhire-com Domain Security
  slug: ayhire-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: get-candidate
  slug: ayhire-com-getCandidate
  url: https://artifacts.apis.io/ayhire-com/skills/ayhire-com-getCandidate.md
slug: ayhire-com
tags:
- Company
- Hiring
- Developer Tools
- Recruiting
- Open Source
website: https://ayhire.com/
---
