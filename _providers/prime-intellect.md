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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 41
  human_in_the_loop: 0
  name: Prime Intellect Agentic Access
  operation_count: 86
  slug: prime-intellect-agentic-access
  summary_line: 86 operations · 41 acting
api_count: 3
apis:
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: 'Secure remote code-execution sandboxes for AI agents. Create and manage Python-3.11-slim-based sandboxes, expose ports for HTTP services running inside the sandbox, open SSH sessions, pull rich error '
  name: Prime Intellect Sandbox API
  slug: prime-intellect-sandbox-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: Hosted reinforcement-learning post-training service ("Lab"). Launch dedicated training runs against a catalog of base models — Qwen3.5 (0.8B through 397B-A17B), Llama 1B/3B Instruct, NVIDIA Nemotron 3
  name: Prime Intellect Training API
  slug: prime-intellect-training-api
- baseURL: https://api.pinference.ai/api/v1
  baseurl_source: declared
  description: OpenAI-compatible inference API for hosted frontier and open models served at api.pinference.ai. Supports streaming chat completions, the full set of OpenAI parameters (temperature, top_p, max_tokens,
  name: Prime Intellect Inference API
  slug: prime-intellect-inference-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The admin-clusters API from Prime Intellect — 4 operation(s) for admin-clusters.
  name: Prime Intellect Admin Clusters API
  slug: prime-intellect-admin-clusters-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The admin-users API from Prime Intellect — 1 operation(s) for admin-users.
  name: Prime Intellect Admin Users API
  slug: prime-intellect-admin-users-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Availability API from Prime Intellect — 7 operation(s) for availability.
  name: Prime Intellect Availability API
  slug: prime-intellect-availability-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Billing API from Prime Intellect — 2 operation(s) for billing.
  name: Prime Intellect Billing API
  slug: prime-intellect-billing-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Disks API from Prime Intellect — 2 operation(s) for disks.
  name: Prime Intellect Disks API
  slug: prime-intellect-disks-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The evals API from Prime Intellect — 5 operation(s) for evals.
  name: Prime Intellect Evals API
  slug: prime-intellect-evals-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Feedback API from Prime Intellect — 1 operation(s) for feedback.
  name: Prime Intellect Feedback API
  slug: prime-intellect-feedback-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The FRP Plugin API from Prime Intellect — 1 operation(s) for frp plugin.
  name: Prime Intellect FRP Plugin API
  slug: prime-intellect-frp-plugin-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The hosted-evaluations API from Prime Intellect — 4 operation(s) for hosted-evaluations.
  name: Prime Intellect Hosted Evaluations API
  slug: prime-intellect-hosted-evaluations-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Images API from Prime Intellect — 7 operation(s) for images.
  name: Prime Intellect Images API
  slug: prime-intellect-images-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Pods API from Prime Intellect — 5 operation(s) for pods.
  name: Prime Intellect Pods API
  slug: prime-intellect-pods-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Secrets API from Prime Intellect — 2 operation(s) for secrets.
  name: Prime Intellect Secrets API
  slug: prime-intellect-secrets-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The SSH Keys API from Prime Intellect — 2 operation(s) for ssh keys.
  name: Prime Intellect SSH Keys API
  slug: prime-intellect-ssh-keys-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The teams API from Prime Intellect — 1 operation(s) for teams.
  name: Prime Intellect Teams API
  slug: prime-intellect-teams-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Template API from Prime Intellect — 2 operation(s) for template.
  name: Prime Intellect Template API
  slug: prime-intellect-template-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The Tunnel API from Prime Intellect — 2 operation(s) for tunnel.
  name: Prime Intellect Tunnel API
  slug: prime-intellect-tunnel-api
- baseURL: https://api.primeintellect.ai
  baseurl_source: declared
  description: The user API from Prime Intellect — 3 operation(s) for user.
  name: Prime Intellect User API
  slug: prime-intellect-user-api
artifact_total: 76
collections:
- collection_type: postman
  name: Prime Intellect Compute admin-clusters API
  slug: postman-prime-intellect-admin-clusters-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters admin-users API
  slug: postman-prime-intellect-admin-users-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Availability API
  slug: postman-prime-intellect-availability-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Billing API
  slug: postman-prime-intellect-billing-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Disks API
  slug: postman-prime-intellect-disks-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters evals API
  slug: postman-prime-intellect-evals-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Feedback API
  slug: postman-prime-intellect-feedback-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters FRP Plugin API
  slug: postman-prime-intellect-frp-plugin-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters hosted-evaluations API
  slug: postman-prime-intellect-hosted-evaluations-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Images API
  slug: postman-prime-intellect-images-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Inference API
  slug: postman-prime-intellect-inference-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Pods API
  slug: postman-prime-intellect-pods-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Sandbox API
  slug: postman-prime-intellect-sandbox-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Secrets API
  slug: postman-prime-intellect-secrets-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters SSH Keys API
  slug: postman-prime-intellect-ssh-keys-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters teams API
  slug: postman-prime-intellect-teams-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Template API
  slug: postman-prime-intellect-template-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters training API
  slug: postman-prime-intellect-training-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters Tunnel API
  slug: postman-prime-intellect-tunnel-api
- collection_type: postman
  name: Prime Intellect Compute admin-clusters user API
  slug: postman-prime-intellect-user-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters API
  slug: open-prime-intellect-admin-clusters-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters admin-users API
  slug: open-prime-intellect-admin-users-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Availability API
  slug: open-prime-intellect-availability-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Billing API
  slug: open-prime-intellect-billing-api
- collection_type: open
  name: Prime Intellect Compute API
  slug: open-prime-intellect-compute-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Disks API
  slug: open-prime-intellect-disks-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters evals API
  slug: open-prime-intellect-evals-api
- collection_type: open
  name: Prime Intellect Evaluations API
  slug: open-prime-intellect-evaluations-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Feedback API
  slug: open-prime-intellect-feedback-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters FRP Plugin API
  slug: open-prime-intellect-frp-plugin-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters hosted-evaluations API
  slug: open-prime-intellect-hosted-evaluations-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Images API
  slug: open-prime-intellect-images-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Inference API
  slug: open-prime-intellect-inference-api
- collection_type: open
  name: Prime Intellect Platform API
  slug: open-prime-intellect-platform-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Pods API
  slug: open-prime-intellect-pods-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Sandbox API
  slug: open-prime-intellect-sandbox-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Secrets API
  slug: open-prime-intellect-secrets-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters SSH Keys API
  slug: open-prime-intellect-ssh-keys-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters teams API
  slug: open-prime-intellect-teams-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Template API
  slug: open-prime-intellect-template-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters training API
  slug: open-prime-intellect-training-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters Tunnel API
  slug: open-prime-intellect-tunnel-api
- collection_type: open
  name: Prime Intellect Compute admin-clusters user API
  slug: open-prime-intellect-user-api
common:
- group: other
  href: https://artifacts.apis.io/prime-intellect/capabilities/prime-intellect-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/prime-intellect-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/prime-intellect/overview
- group: agent
  href: https://artifacts.apis.io/prime-intellect/agentic-access/prime-intellect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prime-intellect-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/prime-intellect/security/prime-intellect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/prime-intellect-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/prime-intellect/security/prime-intellect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prime-intellect-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/prime-intellect/authentication/prime-intellect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prime-intellect-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.primeintellect.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.primeintellect.ai
- group: start
  title: ''
  type: Portal
  url: https://app.primeintellect.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.primeintellect.ai/api-reference/introduction
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.primeintellect.ai/openapi.json
- group: auth
  title: ''
  type: Authentication
  url: https://docs.primeintellect.ai/api-reference/api-keys
- group: build
  title: ''
  type: CLI
  url: https://docs.primeintellect.ai/cli-reference/introduction
- group: build
  title: ''
  type: SDKs
  url: https://github.com/PrimeIntellect-ai/prime
- group: build
  title: ''
  type: SDKs
  url: https://pypi.org/project/prime/
- group: build
  title: ''
  type: SDKs
  url: https://pypi.org/project/prime-sandboxes/
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/PrimeIntellect-ai/verifiers
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/PrimeIntellect-ai/prime-rl
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/PrimeIntellect-ai/renderers
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/PrimeIntellect-ai/research-environments
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/PrimeIntellect-ai/community-environments
- group: build
  title: ''
  type: GitHub
  url: https://github.com/PrimeIntellect-ai
- group: other
  title: ''
  type: HuggingFace
  url: https://huggingface.co/PrimeIntellect
- group: company
  title: ''
  type: Blog
  url: https://www.primeintellect.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.primeintellect.ai/hosted-training/models-and-pricing
- group: commercial
  href: https://artifacts.apis.io/prime-intellect/plans/prime-intellect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prime-intellect-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/prime-intellect/rate-limits/prime-intellect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/prime-intellect-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/prime-intellect/finops/prime-intellect-finops.yml
  title: ''
  type: FinOps
  url: finops/prime-intellect-finops.yml
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/primeintellect
- group: company
  title: ''
  type: Twitter
  url: https://x.com/PrimeIntellect
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/primeintellect-ai
- group: other
  title: ''
  type: Events
  url: https://luma.com/primeintellect
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/PrimeIntellect
- group: operate
  title: ''
  type: Contact
  url: https://www.primeintellect.ai/contact
created: '2026-05-25'
description: 'Prime Intellect is a San Francisco–based startup building an open and decentralized stack for developing and improving AI agents through reinforcement learning. The company combines a 50+ provider GPU compute marketplace (single-node and 1–256 GPU multi-node clusters across H100, H200, B200, and B300), a managed RL post-training service ("Lab") that fine-tunes Qwen3.5, Llama, NVIDIA Nemotron, and OpenAI gpt-oss base models against a 2,500+ environment library (the Environments Hub), secure remote Python sandboxes for agent code execution, OpenAI-compatible inference at api.pinference.ai with LoRA adapter deployments, and an evaluations service that runs against the same environments. Prime Intellect is also the publisher of INTELLECT-3 (100B+ MoE trained with RL), INTELLECT-2 (32B trained via distributed RL), and the SYNTHETIC-2 dataset of four million reasoning traces, and develops the open-source `verifiers` RL library and the `prime-rl` async RL training framework. Everything
  is exposed via a single bearer-token REST API at api.primeintellect.ai, a `prime` Python CLI/SDK (PyPI: `prime`, lightweight `prime-sandboxes`), and the OpenAI protocol on the inference plane.'
finops:
- has_sources: true
  method: derived
  name: Prime Intellect Finops
  primary_unit: 1m input tokens
  service_category: ''
  slug: prime-intellect-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prime-intellect.png
json_schemas:
- name: Prime Intellect Evaluation
  property_count: 10
  slug: prime-intellect-evaluation
- name: Prime Intellect Pod
  property_count: 12
  slug: prime-intellect-pod
- name: Prime Intellect Sandbox
  property_count: 8
  slug: prime-intellect-sandbox
- name: Prime Intellect Training Run
  property_count: 10
  slug: prime-intellect-training-run
jsonld:
- class_count: 0
  name: Prime Intellect Context
  property_count: 8
  slug: prime-intellect-context
layout: provider
modified: '2026-05-25'
name: Prime Intellect
nav: Providers
network: true
overview: 'Prime Intellect publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Sandbox API, Training API, Inference API, and 17 more. Tagged areas include Artificial Intelligence, Reinforcement Learning, GPU Compute, Decentralized Compute, and Foundation Models.


  The Prime Intellect catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Prime Intellect''s developer surface includes authentication, documentation, developer portal, API reference, CLI, GitHub presence, engineering blog, and 27 more developer resources.'
plans:
- name: Prime Intellect Plans Pricing
  plan_count: 12
  slug: prime-intellect-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Prime Intellect Rate Limits
  slug: prime-intellect-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Prime Intellect — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: prime-intellect-jsonschema-spectral-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 17.9
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.76
  coverage:
    artifact_dirs: 23
    catalog_earned: 75.3
    catalog_earned_first_party: 12.0
    catalog_gap: 39.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 9.8
    contract_quality: 68.3
    developer_ergonomics: 70.2
    discoverability: 78.6
    operational_transparency: 21.4
  previous_composite: 50.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 20
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prime-intellect/prime-intellect-2026-06-20T192203.png
security:
- kind: authentication
  name: Prime Intellect Authentication
  slug: prime-intellect-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Prime Intellect Domain Security
  slug: prime-intellect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Prime Intellect Vulnerability Disclosure
  slug: prime-intellect-vulnerability-disclosure
  summary_line: no policy recorded
slug: prime-intellect
tags:
- Artificial Intelligence
- Reinforcement Learning
- GPU Compute
- Decentralized Compute
- Foundation Models
- Inference
- Sandbox
- Training
- Environment
- Evaluation
- LoRA
- Open Source
- Agents
- Model Training
website: https://www.primeintellect.ai
---
