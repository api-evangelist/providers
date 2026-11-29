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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: 'OpenAI-compatible chat completions API (POST /v1/chat/completions) and, for supporting models, an Anthropic-compatible Messages API (POST /v1/messages). Drop-in: point the official OpenAI SDKs at the '
  name: OpenRelay Inference API
  slug: openrelay-inference-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: 'The signed-in user: profile, memberships, and first-time onboarding.'
  name: OpenRelay Account API
  slug: openrelay-account-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Programmatic access keys (vl_…) used to authenticate with this API.
  name: OpenRelay API Keys API
  slug: openrelay-api-keys-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: 'Batch inference jobs: submit a JSONL file of requests, poll status, and download results at a discounted rate. Served by the inference endpoint (inference.openrelay.inc). Batch access is enabled per o'
  name: OpenRelay Batches API
  slug: openrelay-batches-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Prepaid balance, saved cards, deposits, and auto-recharge.
  name: OpenRelay Billing API
  slug: openrelay-billing-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: 'Public catalog: GPU models, availability, pricing, templates, and locations.'
  name: OpenRelay Catalog API
  slug: openrelay-catalog-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Autoscaling inference clusters that serve a container image behind an endpoint.
  name: OpenRelay Clusters API
  slug: openrelay-clusters-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Input and result files for the Batch API (JSONL, up to 200 MB and 50,000 records). Served by the inference endpoint (inference.openrelay.inc).
  name: OpenRelay Files API
  slug: openrelay-files-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  conformant_ops: 1
  description: Machine-to-machine endpoints used by platform infrastructure. Not part of the public API.
  name: OpenRelay Internal API
  slug: openrelay-internal-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Organizations and their members. Most resources are scoped to an org.
  name: OpenRelay Organizations API
  slug: openrelay-organizations-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: 'For GPU providers: applications, nodes, provisioning tokens, and earnings.'
  name: OpenRelay Provider API
  slug: openrelay-provider-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Private container-registry credentials for pulling images.
  name: OpenRelay Registry Credentials API
  slug: openrelay-registry-credentials-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Managed GitHub Actions runner pools.
  name: OpenRelay Runners API
  slug: openrelay-runners-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Point-in-time VM snapshots and forking new VMs from them.
  name: OpenRelay Snapshots API
  slug: openrelay-snapshots-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Org-level SSH public keys that can be attached to VMs.
  name: OpenRelay SSH Keys API
  slug: openrelay-ssh-keys-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Move resources between organizations you belong to.
  name: OpenRelay Transfers API
  slug: openrelay-transfers-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Current-period usage and cost breakdowns.
  name: OpenRelay Usage API
  slug: openrelay-usage-api
- baseURL: https://api.openrelay.inc
  baseurl_source: declared
  description: Subscribe to platform events with signed HTTP callbacks.
  name: OpenRelay Webhooks API
  slug: openrelay-webhooks-api
- baseURL: https://inference.openrelay.inc/v1
  baseurl_source: declared
  description: 'GPU virtual machines: lifecycle, disks, SSH access, and console links.'
  name: OpenRelay V Ms API
  slug: openrelay-vms-api
artifact_total: 49
asyncapis:
- description: ''
  name: Openrelay Webhooks
  slug: openrelay-webhooks
collections:
- collection_type: open
  name: OpenRelay Account API
  slug: open-openrelay-account-api
- collection_type: open
  name: OpenRelay Account API Keys API
  slug: open-openrelay-api-keys-api
- collection_type: open
  name: OpenRelay Account Batches API
  slug: open-openrelay-batches-api
- collection_type: open
  name: OpenRelay Account Billing API
  slug: open-openrelay-billing-api
- collection_type: open
  name: OpenRelay Account Catalog API
  slug: open-openrelay-catalog-api
- collection_type: open
  name: OpenRelay Account Clusters API
  slug: open-openrelay-clusters-api
- collection_type: open
  name: OpenRelay Account Files API
  slug: open-openrelay-files-api
- collection_type: open
  name: OpenRelay Account Internal API
  slug: open-openrelay-internal-api
- collection_type: open
  name: OpenRelay Account Organizations API
  slug: open-openrelay-organizations-api
- collection_type: open
  name: OpenRelay Account Provider API
  slug: open-openrelay-provider-api
- collection_type: open
  name: OpenRelay Account Registry Credentials API
  slug: open-openrelay-registry-credentials-api
- collection_type: open
  name: OpenRelay Account Runners API
  slug: open-openrelay-runners-api
- collection_type: open
  name: OpenRelay Account Snapshots API
  slug: open-openrelay-snapshots-api
- collection_type: open
  name: OpenRelay Account SSH Keys API
  slug: open-openrelay-ssh-keys-api
- collection_type: open
  name: OpenRelay Account Transfers API
  slug: open-openrelay-transfers-api
- collection_type: open
  name: OpenRelay Account Usage API
  slug: open-openrelay-usage-api
- collection_type: open
  name: OpenRelay Account VMs API
  slug: open-openrelay-vms-api
- collection_type: open
  name: OpenRelay Account Webhooks API
  slug: open-openrelay-webhooks-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://openrelay.inc/blog/feed.xml
- group: commercial
  href: https://artifacts.apis.io/openrelay/plans/openrelay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openrelay-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.openrelay.inc/
- group: other
  href: https://artifacts.apis.io/openrelay/capabilities/openrelay-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/openrelay-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/openrelay/overlays/openrelay-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/openrelay-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.openrelay.inc
- group: docs
  title: ''
  type: Documentation
  url: https://docs.openrelay.inc
- group: docs
  title: ''
  type: APIReference
  url: https://docs.openrelay.inc/docs/account/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.openrelay.inc/docs/quickstart
- group: start
  title: ''
  type: SignUp
  url: https://app.openrelay.inc/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://openrelay.inc/pricing
- group: company
  title: ''
  type: Blog
  url: https://openrelay.inc/blog
- group: operate
  title: ''
  type: Support
  url: https://forum.openrelay.inc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenRelayInc
- group: operate
  title: ''
  type: StatusPage
  url: https://openrelay.inc/status
- group: operate
  href: https://artifacts.apis.io/openrelay/changelog/openrelay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openrelay-changelog.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openrelay.inc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openrelay.inc/privacy
- group: auth
  href: https://artifacts.apis.io/openrelay/authentication/openrelay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openrelay-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openrelay/security/openrelay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openrelay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openrelay/security/openrelay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openrelay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openrelay/security/openrelay-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/openrelay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openrelay/conformance/openrelay-conformance.yml
  title: ''
  type: Compliance
  url: conformance/openrelay-conformance.yml
- group: design
  href: https://artifacts.apis.io/openrelay/conformance/openrelay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openrelay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openrelay/well-known/openrelay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openrelay-well-known.yml
- group: agent
  href: https://artifacts.apis.io/openrelay/mcp/openrelay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openrelay-mcp.yml
- group: agent
  href: https://artifacts.apis.io/openrelay/llms/openrelay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openrelay-llms.txt
- group: build
  href: https://artifacts.apis.io/openrelay/cli/openrelay-cli.yml
  title: ''
  type: CLI
  url: cli/openrelay-cli.yml
- group: build
  href: https://artifacts.apis.io/openrelay/packages/openrelay-packages.yml
  title: ''
  type: Packages
  url: packages/openrelay-packages.yml
- group: design
  href: https://artifacts.apis.io/openrelay/lifecycle/openrelay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/openrelay-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/openrelay/conventions/openrelay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/openrelay-conventions.yml
- group: design
  href: https://artifacts.apis.io/openrelay/errors/openrelay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openrelay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openrelay/data-model/openrelay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openrelay-data-model.yml
- group: design
  href: https://artifacts.apis.io/openrelay/asyncapi/openrelay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/openrelay-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/openrelay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/openrelay/terms/openrelay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openrelay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openrelay/privacy/openrelay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openrelay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openrelay/eligibility/openrelay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openrelay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/openrelay/data-license/openrelay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openrelay-data-license.yml
created: '2026-07-17'
description: 'OpenRelay is a Y Combinator-backed distributed GPU cloud for production AI inference — "the CDN of inference." It runs a global mesh of GPUs (RTX 4090/5090, A100, H100) that teams reach through a single API: rent dedicated GPU VMs with SSH and persistent volumes, stand up autoscaling inference clusters behind an endpoint, or call hosted open models via an OpenAI-compatible (and Anthropic Messages-compatible) API. Anyone can also join as a provider and earn on idle compute. The control-plane REST API (api.openrelay.inc) manages orgs, VMs, clusters, snapshots, billing, usage, transfers, provider nodes, batches, files, and webhooks, and is fully driveable from the first-party `orl` CLI — which also ships an official MCP server for agents. Traffic reroutes across healthy nodes in milliseconds, with pricing OpenRelay claims is up to 90% cheaper than the hyperscalers.'
finops:
- has_sources: true
  method: derived
  name: OpenRelay Finops
  primary_unit: gpu-hour
  service_category: ''
  slug: openrelay-finops
  template: false
image: https://openrelay.inc/og-image.png
layout: provider
mcp_servers:
- description: 'Official Model Context Protocol server shipped inside the OpenRelay CLI (orl). It exposes the entire OpenRelay control-plane REST API to Claude and other MCP clients as tools, executing "as you" with '
  name: OpenRelay MCP Server
  slug: openrelay-mcp-server
modified: '2026-10-06'
name: OpenRelay
nav: Providers
network: true
overview: 'OpenRelay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account API, API Keys API, Batches API, and 16 more. Tagged areas include Company, GPU, Inference, Artificial Intelligence, and Machine Learning.


  The OpenRelay catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  OpenRelay''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, support, and 32 more developer resources.'
plans:
- name: OpenRelay Plans Pricing
  plan_count: 4
  slug: openrelay-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: OpenRelay API Rules
  rule_count: 60
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 9
  slug: openrelay-rules
score:
  band: strong
  composite: 61.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.64
      facet: regulatory
      mean: 15.1
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.55
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 57.6
    developer_ergonomics: 56.5
    discoverability: 71.7
    operational_transparency: 54.8
  previous_composite: 61.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: first-party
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
    score: 32.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openrelay/openrelay-2026-08-07T190635.png
security:
- kind: authentication
  name: OpenRelay Authentication
  slug: openrelay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpenRelay Domain Security
  slug: openrelay-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: OpenRelay Vulnerability Disclosure
  slug: openrelay-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 4
skills:
- name: Deploy a GPU VM
  slug: openrelay-deploy-gpu-vm
- name: Manage API keys and webhooks
  slug: openrelay-manage-api-keys-and-webhooks
- name: Run a batch inference job
  slug: openrelay-run-batch-inference
- name: Run an autoscaling inference cluster
  slug: openrelay-run-inference-cluster
slug: openrelay
tags:
- Company
- GPU
- Inference
- Artificial Intelligence
- Machine Learning
- Cloud Compute
- Infrastructure
- OpenAI-Compatible
- GPU Cloud
- LLM
website: https://www.openrelay.inc/
---
