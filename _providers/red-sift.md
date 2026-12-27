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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 1
  name: Red Sift Agentic Access
  operation_count: 59
  slug: red-sift-agentic-access
  summary_line: 59 operations · 29 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: List audit events for an account.
  name: Red Sift Audit Logs API
  slug: red-sift-audit-logs-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: Check the status of bulk operations.
  name: Red Sift Bulk API
  slug: red-sift-bulk-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: Query BigQuery-backed DMARC aggregate report data.
  name: Red Sift DMARC Aggregate Reporting API
  slug: red-sift-dmarc-aggregate-reporting-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: Raw per-record DMARC data for flexible pivot analysis.
  name: Red Sift DMARC Analyst API
  slug: red-sift-dmarc-analyst-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: List and manage DMARC Guardian issues.
  name: Red Sift DMARC Guardian API
  slug: red-sift-dmarc-guardian-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: Query historical DNS snapshots for a domain.
  name: Red Sift DNS History API
  slug: red-sift-dns-history-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: Add, list, retrieve, remove, and report on domains in the account.
  name: Red Sift Domains API
  slug: red-sift-domains-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: Manage DKIM selectors via OnDMARC Dynamic DKIM.
  name: Red Sift Dynamic DKIM API
  slug: red-sift-dynamic-dkim-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: Configure DMARC policy via OnDMARC Dynamic DMARC.
  name: Red Sift Dynamic DMARC API
  slug: red-sift-dynamic-dmarc-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: Configure MTA-STS policy via OnDMARC Dynamic MTA-STS.
  name: Red Sift Dynamic MTA-STS API
  slug: red-sift-dynamic-mta-sts-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: Manage OnDMARC-hosted Dynamic SPF, DKIM, BIMI, DMARC, and MTA-STS services.
  name: Red Sift Dynamic Services API
  slug: red-sift-dynamic-services-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: Configure and manage OnDMARC Dynamic SPF for a domain.
  name: Red Sift Dynamic SPF API
  slug: red-sift-dynamic-spf-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: Classify and manage sending sources for a domain.
  name: Red Sift Email Sources API
  slug: red-sift-email-sources-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: List and retrieve email investigations from the account inbox.
  name: Red Sift Investigate API
  slug: red-sift-investigate-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: Add, list, and remove tags on domains.
  name: Red Sift Tags API
  slug: red-sift-tags-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: Report on SMTP TLS sessions and failures.
  name: Red Sift TLS Reports API
  slug: red-sift-tls-reports-api
- baseURL: https://rpc.redsift.cloud/api/ondmarc/v2
  baseurl_source: declared
  description: Analyze DNS and email authentication for a domain.
  name: Red Sift Tools API
  slug: red-sift-tools-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/red-sift/agentic-access/red-sift-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/red-sift-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/red-sift/plans/red-sift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/red-sift-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/red-sift/rules/red-sift-rules.yml
  title: ''
  type: Spectral
  url: rules/red-sift-rules.yml
- group: design
  href: https://artifacts.apis.io/red-sift/json-ld/red-sift-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/red-sift-context.jsonld
- group: design
  href: https://artifacts.apis.io/red-sift/vocabulary/red-sift-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/red-sift-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/red-sift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/red-sift/data-model/red-sift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/red-sift-data-model.yml
- group: auth
  href: https://artifacts.apis.io/red-sift/authentication/red-sift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/red-sift-authentication.yml
- group: design
  href: https://artifacts.apis.io/red-sift/errors/red-sift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/red-sift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/red-sift/conformance/red-sift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/red-sift-conformance.yml
- group: agent
  href: https://artifacts.apis.io/red-sift/llms/red-sift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/red-sift-llms.txt
- group: agent
  href: https://artifacts.apis.io/red-sift/well-known/red-sift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/red-sift-well-known.yml
- group: other
  href: https://artifacts.apis.io/red-sift/hosts/red-sift-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/red-sift-hosts.yml
- group: other
  href: https://artifacts.apis.io/red-sift/vendors/red-sift-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/red-sift-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redsift.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://redsift.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://redsift.com/pulse-platform/ondmarc/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://redsift.com/company/newsroom
- group: start
  title: ''
  type: Login
  url: https://partners.redsift.com/s/login/?language=en_GB&ec=302&startURL=%2Fs%2F
- group: company
  title: ''
  type: Blog
  url: https://redsift.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.redsift.com/ondmarc/guides/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.redsift.com/
- group: auth
  href: https://artifacts.apis.io/red-sift/security/red-sift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/red-sift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redsift.com/
created: '2026-12-20'
description: Red Sift provides proactive security solutions that help organizations protect their digital presence and data from cyber threats. Their platform offers threat detection, incident response, and security automation tools, enabling safer internet experiences for enterprises and their customers. By leveraging real‑time intelligence and advanced analytics, Red Sift empowers security teams to identify and mitigate attacks quickly, reducing risk and operational overhead.
image: https://images.prismic.io/red-sift/aTAJGnNYClf9nwai_Meta_image_only.png?auto=format,compress
json_schemas:
- name: PivotColumnNode
  property_count: 3
  slug: red-sift-pivot-column-node
jsonld:
- class_count: 1
  name: Red Sift Context
  property_count: 3
  slug: red-sift-context
layout: provider
modified: '2026-12-20'
name: Red Sift
nav: Providers
network: true
overview: 'Red Sift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Audit Logs API, Bulk API, DMARC Aggregate Reporting API, and 14 more. Tagged areas include Security, Cybersecurity, Threat Detection, Incident Response, and Automation.


  The Red Sift catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Red Sift''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: Red Sift Plans Pricing
  plan_count: 4
  slug: red-sift-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Red Sift API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 3
  slug: red-sift-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 15.1
      score: 23.1
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 47.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.74
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 68.2
    developer_ergonomics: 36.6
    discoverability: 85.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Red Sift Authentication
  slug: red-sift-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Red Sift Domain Security
  slug: red-sift-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: red-sift-dynamic-mta-sts-setup
  slug: red-sift-dynamic-mta-sts-setup
  url: https://artifacts.apis.io/red-sift/skills/red-sift-dynamic-mta-sts-setup.md
slug: red-sift
tags:
- Security
- Cybersecurity
- Threat Detection
- Incident Response
- Automation
website: https://redsift.com/
---
