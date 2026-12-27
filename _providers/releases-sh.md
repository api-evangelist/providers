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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 3
  name: Release Notes Index Agentic Access
  operation_count: 94
  slug: releases-sh-agentic-access
  summary_line: 94 operations · 31 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: 'The signed-in caller: follows, the personalized feed, publish tokens, and semantic alerts. Session cookie or user Bearer (`relu_` / OAuth JWT).'
  name: Release Notes Index Account API
  slug: releases-sh-account-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: Self-serve user API keys.
  name: Release Notes Index Authentication API
  slug: releases-sh-authentication-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: Curated, named org playlists independent of category.
  name: Release Notes Index Collections API
  slug: releases-sh-collections-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: Product feedback from users.
  name: Release Notes Index Feedback API
  slug: releases-sh-feedback-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: 'Self-serve listing: manifest validation, activation, and ownership claims.'
  name: Release Notes Index Listing API
  slug: releases-sh-listing-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: On-demand resolution helpers.
  name: Release Notes Index Lookups API
  slug: releases-sh-lookups-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: Organizations — top-level publisher of releases.
  name: Release Notes Index Orgs API
  slug: releases-sh-orgs-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: AI-generated org and product summaries.
  name: Release Notes Index Overviews API
  slug: releases-sh-overviews-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: Optional grouping layer between orgs and sources.
  name: Release Notes Index Products API
  slug: releases-sh-products-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: Source recommendations from users.
  name: Release Notes Index Recommendations API
  slug: releases-sh-recommendations-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: Vectorize-backed similarity rails for releases and sources.
  name: Release Notes Index Related API
  slug: releases-sh-related-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: Individual release entries.
  name: Release Notes Index Releases API
  slug: releases-sh-releases-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: Lexical, semantic, and hybrid search.
  name: Release Notes Index Search API
  slug: releases-sh-search-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: Site-wide notices.
  name: Release Notes Index Site API
  slug: releases-sh-site-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: Changelog sources owned by an org.
  name: Release Notes Index Sources API
  slug: releases-sh-sources-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: Public registry statistics.
  name: Release Notes Index Stats API
  slug: releases-sh-stats-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: Categories and tags.
  name: Release Notes Index Taxonomy API
  slug: releases-sh-taxonomy-api
- baseURL: https://api.releases.sh/v1
  baseurl_source: declared
  description: Webhook subscription management.
  name: Release Notes Index Webhooks API
  slug: releases-sh-webhooks-api
artifact_total: 30
asyncapis:
- description: ''
  name: Releases Sh Webhooks
  slug: releases-sh-webhooks
common:
- group: other
  href: https://artifacts.apis.io/releases-sh/capabilities/releases-sh-capability-edges.yml
  title: Release Notes Index Business Capability Map
  type: CapabilityMap
  url: capabilities/releases-sh-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/releases-sh/agentic-access/releases-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/releases-sh-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/releases-sh/rules/releases-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/releases-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/releases-sh/json-ld/releases-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/releases-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/releases-sh/vocabulary/releases-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/releases-sh-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/releases-sh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/releases-sh/asyncapi/releases-sh-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/releases-sh-webhooks.yml
- group: design
  href: https://artifacts.apis.io/releases-sh/data-model/releases-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/releases-sh-data-model.yml
- group: build
  href: https://artifacts.apis.io/releases-sh/cli/releases-sh-cli.yml
  title: ''
  type: CLI
  url: cli/releases-sh-cli.yml
- group: design
  href: https://artifacts.apis.io/releases-sh/conventions/releases-sh-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/releases-sh-conventions.yml
- group: design
  href: https://artifacts.apis.io/releases-sh/conventions/releases-sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/releases-sh-conventions.yml
- group: auth
  href: https://artifacts.apis.io/releases-sh/authentication/releases-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/releases-sh-authentication.yml
- group: design
  href: https://artifacts.apis.io/releases-sh/errors/releases-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/releases-sh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/releases-sh/conformance/releases-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/releases-sh-conformance.yml
- group: agent
  href: https://artifacts.apis.io/releases-sh/llms/releases-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/releases-sh-llms.txt
- group: auth
  href: https://artifacts.apis.io/releases-sh/well-known/releases-sh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/releases-sh-security.txt
- group: agent
  href: https://artifacts.apis.io/releases-sh/well-known/releases-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/releases-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/releases-sh/hosts/releases-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/releases-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/releases-sh/vendors/releases-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/releases-sh-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://releases.sh/terms
- group: auth
  title: ''
  type: Security
  url: https://releases.sh/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://releases.sh/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://releases.sh/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://releases.sh/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/buildinternet/releases
- group: docs
  title: ''
  type: APIReference
  url: https://releases.sh/docs/api/reference
- group: auth
  href: https://artifacts.apis.io/releases-sh/security/releases-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/releases-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/releases-sh/security/releases-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/releases-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://releases.sh/
created: '2026-11-22'
description: Release Notes Index aggregates product release announcements and changelogs from across the web, providing a searchable registry for developers, analysts, and automation tools. The platform indexes releases, offers API access, and enables querying via terminal, code, or MCP client, facilitating integration into CI pipelines and data workflows.
image: https://releases.sh/opengraph-image?28158542fdf18b70
jsonld:
- class_count: 1
  name: Releases Sh Context
  property_count: 1
  slug: releases-sh-context
layout: provider
modified: '2026-11-22'
name: Release Notes Index
nav: Providers
network: true
overview: 'Release Notes Index publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Account API, Authentication API, Collections API, and 15 more. Tagged areas include Release Notes, Index, Open Data, and Automation.


  The Release Notes Index catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Release Notes Index''s developer surface includes CLI, authentication, pricing, documentation, changelog, API reference, and 23 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Release Notes Index API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 5
  slug: releases-sh-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 42.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.85
  coverage:
    artifact_dirs: 24
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 62.3
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Release Notes Index Authentication
  slug: releases-sh-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Release Notes Index Domain Security
  slug: releases-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Release Notes Index Vulnerability Disclosure
  slug: releases-sh-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: releases-sh-claim-and-activate
  slug: releases-sh-claim-and-activate
  url: https://artifacts.apis.io/releases-sh/skills/releases-sh-claim-and-activate.md
- name: releases-sh-create-and-test-webhook
  slug: releases-sh-create-and-test-webhook
  url: https://artifacts.apis.io/releases-sh/skills/releases-sh-create-and-test-webhook.md
- name: releases-sh-manage-api-keys
  slug: releases-sh-manage-api-keys
  url: https://artifacts.apis.io/releases-sh/skills/releases-sh-manage-api-keys.md
- name: releases-sh-manage-publish-tokens
  slug: releases-sh-manage-publish-tokens
  url: https://artifacts.apis.io/releases-sh/skills/releases-sh-manage-publish-tokens.md
- name: releases-sh-publish-source-releases
  slug: releases-sh-publish-source-releases
  url: https://artifacts.apis.io/releases-sh/skills/releases-sh-publish-source-releases.md
slug: releases-sh
tags:
- Release Notes
- Index
- Open Data
- Automation
website: https://releases.sh/
---
