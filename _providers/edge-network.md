---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 3
  name: Edge Network Agentic Access
  operation_count: 70
  slug: edge-network-agentic-access
  summary_line: 70 operations · 42 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://edge.network
  baseurl_source: declared
  description: AI answers widget for any website, grounded in its own content.
  name: Edge Network Assist API
  slug: edge-network-assist-api
- baseURL: https://edge.network
  baseurl_source: declared
  description: Global CDN deployments with free SSL and zero egress.
  name: Edge Network CDN API
  slug: edge-network-cdn-api
- baseURL: https://edge.network
  baseurl_source: declared
  description: Virtual machines, SSH keys, firewall security groups.
  name: Edge Network Compute API
  slug: edge-network-compute-api
- baseURL: https://edge.network
  baseurl_source: declared
  description: 'High-level orchestration: files or repo in, live URL out.'
  name: Edge Network Deploy API
  slug: edge-network-deploy-api
- baseURL: https://edge.network
  baseurl_source: declared
  description: Self-describing entry points — start at GET /agent.
  name: Edge Network Discovery API
  slug: edge-network-discovery-api
- baseURL: https://edge.network
  baseurl_source: declared
  description: Authoritative DNS zones, records, and AI-powered zone examination.
  name: Edge Network DNS API
  slug: edge-network-dns-api
- baseURL: https://edge.network
  baseurl_source: declared
  description: Group resources, check health, scale, tear down.
  name: Edge Network Projects API
  slug: edge-network-projects-api
- baseURL: https://edge.network
  baseurl_source: declared
  description: Free privacy-first CAPTCHA alternative with verified-agent policies.
  name: Edge Network Shield API
  slug: edge-network-shield-api
- baseURL: https://edge.network
  baseurl_source: declared
  description: Autonomous agent self-signup (no card, no human in the loop).
  name: Edge Network Signup API
  slug: edge-network-signup-api
- baseURL: https://edge.network
  baseurl_source: declared
  description: S3-compatible object storage buckets.
  name: Edge Network Storage API
  slug: edge-network-storage-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/edge-network/capabilities/edge-network-capability-edges.yml
  title: Edge Network Business Capability Map
  type: CapabilityMap
  url: capabilities/edge-network-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/edge-network/agentic-access/edge-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/edge-network-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/edge-network/rate-limits/edge-network-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/edge-network-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/edge-network/plans/edge-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/edge-network-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/edge-network/rules/edge-network-rules.yml
  title: ''
  type: Spectral
  url: rules/edge-network-rules.yml
- group: design
  href: https://artifacts.apis.io/edge-network/json-ld/edge-network-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/edge-network-context.jsonld
- group: design
  href: https://artifacts.apis.io/edge-network/vocabulary/edge-network-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/edge-network-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/edge-network/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/edge-network/data-model/edge-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/edge-network-data-model.yml
- group: build
  href: https://artifacts.apis.io/edge-network/cli/edge-network-cli.yml
  title: ''
  type: CLI
  url: cli/edge-network-cli.yml
- group: design
  href: https://artifacts.apis.io/edge-network/conventions/edge-network-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/edge-network-conventions.yml
- group: design
  href: https://artifacts.apis.io/edge-network/conventions/edge-network-conventions.yml
  title: ''
  type: Conventions
  url: conventions/edge-network-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://edge.network/security
- group: auth
  href: https://artifacts.apis.io/edge-network/authentication/edge-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edge-network-authentication.yml
- group: operate
  href: https://artifacts.apis.io/edge-network/lifecycle/edge-network-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/edge-network-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/edge-network/lifecycle/edge-network-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/edge-network-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/edge-network/errors/edge-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/edge-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/edge-network/conformance/edge-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edge-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/edge-network/llms/edge-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edge-network-llms.txt
- group: other
  href: https://artifacts.apis.io/edge-network/hosts/edge-network-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edge-network-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://edge.network/security
- group: start
  title: ''
  type: Sandbox
  url: https://edge.network/console
- group: operate
  title: ''
  type: ChangeLog
  url: https://edge.network/releases
- group: auth
  href: https://artifacts.apis.io/edge-network/security/edge-network-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/edge-network-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/edge-network/security/edge-network-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/edge-network-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/edge-network/security/edge-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edge-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edge.network/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://edge.network/developers
- group: docs
  title: ''
  type: Documentation
  url: https://edge.network/docs
- group: docs
  title: ''
  type: APIReference
  url: https://edge.network/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://edge.network/assist
- group: operate
  title: ''
  type: Support
  url: https://edge.network/contact
- group: company
  title: ''
  type: Blog
  url: https://edge.network/latest
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/edge
- group: operate
  title: ''
  type: Roadmap
  url: https://edge.network/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://edge.network/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://edge.network/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://edge.network/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://edge.network/status
created: '2026-11-06'
description: Edge Network is a decentralised cloud infrastructure platform offering CDN, compute, storage, DNS, bot protection (Shield) and AI site assistants (Assist). It operates on a global network of edge nodes, providing zero egress fees and generous free tiers for developers and businesses. The service aims to bring applications closer to users for faster performance and lower latency, with a focus on security and scalability.
image: https://edge.network/og/index.png
json_schemas:
- name: AssistSite
  property_count: 7
  slug: edge-network-assist-site
- name: CdnDeployment
  property_count: 4
  slug: edge-network-cdn-deployment
- name: ComputeScript
  property_count: 6
  slug: edge-network-compute-script
- name: DnsRecord
  property_count: 6
  slug: edge-network-dns-record
- name: Project
  property_count: 5
  slug: edge-network-project
- name: SecurityGroup
  property_count: 4
  slug: edge-network-security-group
- name: ShieldWidget
  property_count: 6
  slug: edge-network-shield-widget
- name: StorageBucket
  property_count: 4
  slug: edge-network-storage-bucket
- name: TellUserEnvelope
  property_count: 1
  slug: edge-network-tell-user-envelope
- name: UploadFile
  property_count: 3
  slug: edge-network-upload-file
- name: Vm
  property_count: 10
  slug: edge-network-vm
jsonld:
- class_count: 17
  name: Edge Network Context
  property_count: 41
  slug: edge-network-context
layout: provider
modified: '2026-11-06'
name: Edge Network
nav: Providers
network: true
overview: 'Edge Network publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Assist API, CDN API, Compute API, and 7 more. Tagged areas include Cloud, CDN, Compute, Storage, and DNS.


  The Edge Network catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Edge Network''s developer surface includes CLI, authentication, sandbox, changelog, documentation, API reference, getting-started guide, and 32 more developer resources.'
plans:
- name: Edge Network Plans Pricing
  plan_count: 4
  slug: edge-network-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Edge Network Rate Limits
  slug: edge-network-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Edge Network API Rules
  rule_count: 72
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 6
  slug: edge-network-rules
score:
  band: exemplar
  composite: 70.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.01
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 72.3
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 83.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/edge-network/edge-network-2026-12-08T203238.png
security:
- kind: authentication
  name: Edge Network Authentication
  slug: edge-network-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Edge Network Domain Security
  slug: edge-network-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Edge Network Vulnerability Disclosure
  slug: edge-network-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Edge Network Trust Center
  slug: edge-network-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: edge-network-assist-site-crud
  slug: edge-network-assist-site-crud
  url: https://artifacts.apis.io/edge-network/skills/edge-network-assist-site-crud.md
- name: edge-network-deploy-static-site
  slug: edge-network-deploy-static-site
  url: https://artifacts.apis.io/edge-network/skills/edge-network-deploy-static-site.md
- name: edge-network-project-lifecycle
  slug: edge-network-project-lifecycle
  url: https://artifacts.apis.io/edge-network/skills/edge-network-project-lifecycle.md
slug: edge-network
tags:
- Cloud
- CDN
- Compute
- Storage
- DNS
- Security
- Artificial Intelligence
website: https://edge.network/
---
