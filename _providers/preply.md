---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Preply Agentic Access
  operation_count: 2
  slug: preply-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://preply.com/api/chatgpt_openapi
  baseurl_source: declared
  description: The Chatgpt Openapi API from Preply — 2 operation(s) for chatgpt openapi.
  name: Preply Chatgpt Openapi API
  slug: preply-chatgpt-openapi-api
artifact_total: 7
collections:
- collection_type: open
  name: Preply plugin Chatgpt Openapi API
  slug: open-preply-chatgpt-openapi-api
common:
- group: agent
  href: https://artifacts.apis.io/preply/skills/preply-find-a-tutor.md
  title: ''
  type: AgentSkill
  url: skills/preply-find-a-tutor.md
- group: other
  href: https://artifacts.apis.io/preply/overlays/preply-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/preply-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://preply.com
- group: company
  title: ''
  type: Blog
  url: https://preply.com/en/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.preply.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.preply.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://termsofuse.preply.com/terms_of_use/en_TermsOfService.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://termsofuse.preply.com/terms_of_use/en_PrivacyPolicy.pdf
- group: agent
  href: https://artifacts.apis.io/preply/mcp/preply-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/preply-mcp.yml
- group: agent
  href: https://artifacts.apis.io/preply/llms/preply-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/preply-llms.txt
- group: agent
  href: https://artifacts.apis.io/preply/well-known/preply-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/preply-well-known.yml
- group: auth
  href: https://artifacts.apis.io/preply/well-known/preply-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/preply-security.txt
- group: design
  href: https://artifacts.apis.io/preply/conformance/preply-conformance.yml
  title: ''
  type: Conformance
  url: conformance/preply-conformance.yml
- group: design
  href: https://artifacts.apis.io/preply/lifecycle/preply-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/preply-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/preply/agentic-access/preply-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/preply-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/preply/security/preply-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/preply-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://preply.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/preply/security/preply-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preply-domain-security.yml
- group: other
  href: https://artifacts.apis.io/preply/privacy/preply-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/preply-privacy-policy.yml
created: '2026-07-17'
description: Preply is a global online language-learning marketplace that connects learners with private tutors across dozens of languages, offering one-on-one video lessons, flexible scheduling and a satisfaction-backed tutor-replacement guarantee. Alongside its consumer marketplace, Preply runs Preply Business, an enterprise language-training offering with SSO, automated user provisioning and LMS integrations. Preply exposes a small public, unauthenticated tutor-search API (originally published as an OpenAI/ChatGPT plugin) that lets applications and agents search tutors by subject, price, availability and language and fetch individual tutor profiles. This profile was enriched by the API Evangelist pipeline from Preply's public surface.
image: https://static.preply.com/ds/icons/favicon-ua.ico
layout: provider
modified: '2026-07-20'
name: Preply
nav: Providers
network: true
overview: 'Preply publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Chatgpt Openapi API. Tagged areas include Company, Education, Language Learning, Tutoring, and Marketplace.


  The Preply catalog on APIs.io includes 1 Spectral governance ruleset.


  Preply''s developer surface includes engineering blog, support, and 17 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Preply API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: preply-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 18.4
      score: 26.5
      weight: 0.15
    base: 34.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.48
  coverage:
    artifact_dirs: 22
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 43.5
    contract_governance: 18.2
    contract_quality: 47.4
    developer_ergonomics: 8.7
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/preply/preply-2026-10-11T191642.png
security:
- kind: domain-security
  name: Preply Domain Security
  slug: preply-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Preply Vulnerability Disclosure
  slug: preply-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: Find a Preply tutor
  slug: preply-find-a-tutor
  url: https://artifacts.apis.io/preply/skills/preply-find-a-tutor.md
slug: preply
tags:
- Company
- Education
- Language Learning
- Tutoring
- Marketplace
- EdTech
- Search
website: https://preply.com
---
