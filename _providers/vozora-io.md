---
access_model:
  confidence: medium
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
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
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 6
  name: Bankside Technology Ltd Agentic Access
  operation_count: 57
  slug: vozora-io-agentic-access
  summary_line: 57 operations · 35 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: /api/v1
  baseurl_source: spec
  description: The account API from Bankside Technology Ltd, for account.
  name: Bankside Technology Ltd Account API
  slug: vozora-io-account-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The backups API from Bankside Technology Ltd, for backups.
  name: Bankside Technology Ltd Backups API
  slug: vozora-io-backups-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The billing API from Bankside Technology Ltd, for billing.
  name: Bankside Technology Ltd Billing API
  slug: vozora-io-billing-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The buckets API from Bankside Technology Ltd, for buckets.
  name: Bankside Technology Ltd Buckets API
  slug: vozora-io-buckets-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The dns API from Bankside Technology Ltd, for dns.
  name: Bankside Technology Ltd Dns API
  slug: vozora-io-dns-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The firewall API from Bankside Technology Ltd, for firewall.
  name: Bankside Technology Ltd Firewall API
  slug: vozora-io-firewall-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The firewalls API from Bankside Technology Ltd, for firewalls.
  name: Bankside Technology Ltd Firewalls API
  slug: vozora-io-firewalls-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The images API from Bankside Technology Ltd, for images.
  name: Bankside Technology Ltd Images API
  slug: vozora-io-images-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The networks API from Bankside Technology Ltd, for networks.
  name: Bankside Technology Ltd Networks API
  slug: vozora-io-networks-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The plans API from Bankside Technology Ltd, for plans.
  name: Bankside Technology Ltd Plans API
  slug: vozora-io-plans-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The servers API from Bankside Technology Ltd, for servers.
  name: Bankside Technology Ltd Servers API
  slug: vozora-io-servers-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The snapshots API from Bankside Technology Ltd, for snapshots.
  name: Bankside Technology Ltd Snapshots API
  slug: vozora-io-snapshots-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The ssh API from Bankside Technology Ltd, for ssh.
  name: Bankside Technology Ltd Ssh API
  slug: vozora-io-ssh-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The storage API from Bankside Technology Ltd, for storage.
  name: Bankside Technology Ltd Storage API
  slug: vozora-io-storage-api
- baseURL: /api/v1
  baseurl_source: spec
  description: The volumes API from Bankside Technology Ltd, for volumes.
  name: Bankside Technology Ltd Volumes API
  slug: vozora-io-volumes-api
artifact_total: 27
common:
- group: other
  href: https://artifacts.apis.io/vozora-io/capabilities/vozora-io-capability-edges.yml
  title: Bankside Technology Ltd Business Capability Map
  type: CapabilityMap
  url: capabilities/vozora-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vozora-io/agentic-access/vozora-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vozora-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vozora-io/plans/vozora-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vozora-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vozora-io/rules/vozora-io-rules.yml
  title: ''
  type: Spectral
  url: rules/vozora-io-rules.yml
- group: design
  href: https://artifacts.apis.io/vozora-io/json-ld/vozora-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vozora-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/vozora-io/vocabulary/vozora-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vozora-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vozora-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vozora-io/data-model/vozora-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vozora-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/vozora-io/security/vozora-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vozora-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vozora-io/authentication/vozora-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vozora-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/vozora-io/errors/vozora-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vozora-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vozora-io/conformance/vozora-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vozora-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vozora-io/llms/vozora-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vozora-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/vozora-io/well-known/vozora-io-vozora-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vozora-io-vozora-security.txt
- group: auth
  href: https://artifacts.apis.io/vozora-io/well-known/vozora-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vozora-io-security.txt
- group: agent
  href: https://artifacts.apis.io/vozora-io/well-known/vozora-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vozora-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/vozora-io/hosts/vozora-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vozora-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/vozora-io/vendors/vozora-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vozora-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.vozora.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://www.vozora.io/docs/api/reference
- group: auth
  href: https://artifacts.apis.io/vozora-io/security/vozora-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vozora-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vozora-io/security/vozora-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vozora-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vozora.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.vozora.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vozora.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.vozora.io/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://www.vozora.io/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vozora.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vozora.io/privacy
created: '2026-11-28'
description: Bankside Technology Ltd, trading as Vozora, provides UK‑based VPS hosting billed by the minute. The company runs its own network with dedicated IPv4 and IPv6 addresses, NVMe storage, and offers hourly and monthly plans for developers, bots, and small sites. It emphasizes transparency, open‑source tooling, and a waitlist‑driven launch model, with documentation, pricing, and support available publicly.
image: https://www.vozora.io/og/default.png?v=20261118
jsonld:
- class_count: 1
  name: Vozora Io Context
  property_count: 1
  slug: vozora-io-context
layout: provider
modified: '2026-11-28'
name: Bankside Technology Ltd
nav: Providers
network: true
overview: 'Bankside Technology Ltd publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, Backups API, Billing API, and 12 more. Tagged areas include Hosting, VPS, United Kingdom, Cloud, and Infrastructure.


  The Bankside Technology Ltd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bankside Technology Ltd''s developer surface includes authentication, getting-started guide, API reference, documentation, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: Bankside Technology Ltd Plans Pricing
  plan_count: 4
  slug: vozora-io-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Bankside Technology Ltd API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: vozora-io-rules
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.24
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 50.4
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Bankside Technology Ltd Authentication
  slug: vozora-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Bankside Technology Ltd Domain Security
  slug: vozora-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bankside Technology Ltd Vulnerability Disclosure
  slug: vozora-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: vozora-io-create-and-manage-server
  slug: vozora-io-create-and-manage-server
  url: https://artifacts.apis.io/vozora-io/skills/vozora-io-create-and-manage-server.md
- name: vozora-io-create-bucket
  slug: vozora-io-create-bucket
  url: https://artifacts.apis.io/vozora-io/skills/vozora-io-create-bucket.md
- name: vozora-io-network-provision
  slug: vozora-io-network-provision
  url: https://artifacts.apis.io/vozora-io/skills/vozora-io-network-provision.md
- name: vozora-io-rotate-storage-key
  slug: vozora-io-rotate-storage-key
  url: https://artifacts.apis.io/vozora-io/skills/vozora-io-rotate-storage-key.md
- name: vozora-io-volume-lifecycle
  slug: vozora-io-volume-lifecycle
  url: https://artifacts.apis.io/vozora-io/skills/vozora-io-volume-lifecycle.md
slug: vozora-io
tags:
- Hosting
- VPS
- United Kingdom
- Cloud
- Infrastructure
website: https://vozora.io/
---
