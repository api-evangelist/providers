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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ReferralCode.com Agentic Access
  operation_count: 4
  slug: referralcode-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://referralcode.com
  baseurl_source: declared
  description: The Categories.json API from ReferralCode.com, for categories.json.
  name: ReferralCode.com Categories.json API
  slug: referralcode-com-categories-json-api
- baseURL: https://referralcode.com
  baseurl_source: declared
  description: The Deals API from ReferralCode.com, for deals.
  name: ReferralCode.com Deals API
  slug: referralcode-com-deals-api
- baseURL: https://referralcode.com
  baseurl_source: declared
  description: The Deals.json API from ReferralCode.com, for deals.json.
  name: ReferralCode.com Deals.json API
  slug: referralcode-com-deals-json-api
- baseURL: https://referralcode.com
  baseurl_source: declared
  description: The Report.json API from ReferralCode.com, for report.json.
  name: ReferralCode.com Report.json API
  slug: referralcode-com-report-json-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/referralcode-com/agentic-access/referralcode-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/referralcode-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/referralcode-com/rules/referralcode-com-rules.yml
  title: ''
  type: Spectral
  url: rules/referralcode-com-rules.yml
- group: design
  href: https://artifacts.apis.io/referralcode-com/json-ld/referralcode-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/referralcode-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/referralcode-com/vocabulary/referralcode-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/referralcode-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/referralcode-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/referralcode-com/data-model/referralcode-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/referralcode-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/referralcode-com/errors/referralcode-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/referralcode-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/referralcode-com/conformance/referralcode-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/referralcode-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/referralcode-com/llms/referralcode-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/referralcode-com-llms.txt
- group: build
  href: https://artifacts.apis.io/referralcode-com/mcp/referralcode-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/referralcode-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/referralcode-com/mcp/referralcode-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/referralcode-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/referralcode-com/well-known/referralcode-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/referralcode-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/referralcode-com/hosts/referralcode-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/referralcode-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/referralcode-com/vendors/referralcode-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/referralcode-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://referralcode.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://referralcode.com/privacy/
- group: auth
  href: https://artifacts.apis.io/referralcode-com/security/referralcode-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/referralcode-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://referralcode.com
- group: docs
  title: ''
  type: Documentation
  url: https://referralcode.com/openapi.json
- group: agent
  title: ''
  type: llms.txt
  url: https://referralcode.com/llms.txt
created: '2026-12-16'
description: ReferralCode.com offers a free, read‑only API that lists two‑way referral programs, providing referral codes and links that grant sign‑up bonuses such as cash, crypto, or gift cards. The service aggregates 52 active referral offers, detailing the reward amount, required actions, and eligibility criteria, enabling developers to integrate referral data into their applications without authentication.
image: https://referralcode.com/og/home.png
json_schemas:
- name: Deal
  property_count: 22
  slug: referralcode-com-deal
jsonld:
- class_count: 1
  name: Referralcode Com Context
  property_count: 22
  slug: referralcode-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at referralcode.com.
  name: ReferralCode.com MCP Server
  slug: referralcode-com-mcp-yml
modified: '2026-12-16'
name: ReferralCode.com
nav: Providers
network: true
overview: 'ReferralCode.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Categories.json API, Deals API, Deals.json API, and 1 more. Tagged areas include Referrals, Free, No Auth, and Marketing.


  The ReferralCode.com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ReferralCode.com''s developer surface includes documentation and 19 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: ReferralCode.com API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: referralcode-com-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 15.1
      score: 14.8
      weight: 0.15
    base: 33.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.75
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 48.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 57.3
    developer_ergonomics: 11.0
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: ReferralCode.com Domain Security
  slug: referralcode-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: deals
  slug: referralcode-com-deals-skill
  url: https://artifacts.apis.io/referralcode-com/skills/referralcode-com-deals-skill.md
slug: referralcode-com
tags:
- Referrals
- Free
- No Auth
- Marketing
website: https://referralcode.com
---
