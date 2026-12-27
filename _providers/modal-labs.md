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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Modal Agentic Access
  operation_count: 3
  slug: modal-labs-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: Decorate Python functions with @app.function to run them remotely on Modal's cloud. Invoke deployed functions synchronously (.remote), asynchronously (.spawn), in parallel (.map), or look them up from
  name: Modal Functions and Remote Invocation
  slug: modal-labs-functions-api
- description: Distributed, high-performance file system volumes for sharing state across functions and containers, managed via modal.Volume in the SDK and the `modal volume` CLI. Read/write, commit, and reload oper
  name: Modal Volumes
  slug: modal-labs-volumes-api
- description: Distributed key-value store (modal.Dict) and distributed queue (modal.Queue) for passing state and messages between functions and containers. Accessed exclusively through the SDK; no public REST inter
  name: Modal Dicts and Queues
  slug: modal-labs-dicts-queues-api
- description: 'Securely inject environment variables and credentials into functions and sandboxes via modal.Secret, managed in the dashboard, CLI, or SDK (Secret.from_name / from_dict). SDK/CLI-only; no public REST '
  name: Modal Secrets
  slug: modal-labs-secrets-api
- description: Run functions on a recurring schedule using modal.Period or modal.Cron passed to @app.function(schedule=...). Schedules are declared in code and managed through deployment; there is no REST scheduling
  name: Modal Cron and Scheduled Functions
  slug: modal-labs-scheduled-api
- description: Define container images programmatically with modal.Image (from_registry, debian_slim, pip_install, run_commands) and attach GPUs by passing gpu= (T4, L4, A10, L40S, A100, H100, H200, B200) to a funct
  name: Modal Images and GPU
  slug: modal-labs-images-gpu-api
- description: 'The `modal` command-line interface for deploying apps, running functions, tailing logs, managing volumes/secrets/dicts, and launching shells. Wraps the same gRPC control plane the SDK uses; it is the '
  name: Modal CLI
  slug: modal-labs-cli
- baseURL: https://<workspace>--<app>-<function>.modal.run
  baseurl_source: declared
  description: The Modal Web Endpoints (Representative) API from Modal — 2 operation(s) for modal web endpoints (representative).
  name: Modal Web Endpoints (Representative) API
  phrasing_intents:
  - id: invokeGetEndpoint
    intent: Call a GET web endpoint
    question: How do I call a GET endpoint on my Modal web app?
  - id: invokePostEndpoint
    intent: Call a POST web endpoint
    question: How do I POST to a web endpoint on my Modal web app?
  - id: invokeAsgiRoute
    intent: Call a route on an ASGI/WSGI app
    question: How do I call an arbitrary route on an ASGI or WSGI app?
  phrasing_ops: 3
  slug: modal-labs-modal-web-endpoints-representative-api
- description: Defines, deploys, and invokes serverless Python Functions on Modal with per-function GPU/CPU/memory configuration, autoscaling, and sub-second cold starts.
  name: Modal Functions API
  slug: modal-functions-api
- description: Logical grouping of functions, classes, and resources deployed and versioned together as an App.
  name: Modal Apps API
  slug: modal-apps-api
- description: Spins up isolated, GPU-capable sandbox containers for running untrusted code (LLM agents, tool use, code-interpreter workflows) with file-system and network controls.
  name: Modal Sandboxes API
  slug: modal-sandboxes-api
- description: Builds, caches, and rehydrates container images with pip / conda / apt / uv layers and supports custom Dockerfiles for function and sandbox runtimes.
  name: Modal Images API
  slug: modal-images-api
- description: Distributed read/write Volumes for persistent storage of model weights, datasets, and caches across function invocations.
  name: Modal Volumes API
  slug: modal-volumes-api
- description: Network File Systems for shared, mountable file storage across multiple functions and sandboxes.
  name: Modal Network File Systems API
  slug: modal-network-file-systems-api
- description: Stores environment-variable secrets and API keys, mountable into functions and sandboxes at runtime.
  name: Modal Secrets API
  slug: modal-secrets-api
- description: Publishes HTTP, WebSocket, and ASGI/WSGI web endpoints (FastAPI, Flask, Streamlit) backed by serverless Modal containers with custom domains and TLS.
  name: Modal Web Endpoints API
  slug: modal-web-endpoints-api
- description: Schedules functions to run on cron expressions with retries, time-zone awareness, and job history.
  name: Modal Cron API
  slug: modal-cron-api
- description: Distributed FIFO queues for asynchronous workloads, work-stealing, and producer/consumer patterns across functions.
  name: Modal Queues API
  slug: modal-queues-api
- description: Distributed dictionaries (key-value stores) for sharing state between functions and across container restarts.
  name: Modal Dicts API
  slug: modal-dicts-api
- description: Forwards local ports into Modal containers (and vice versa) for development, debugging, and hybrid networking.
  name: Modal Tunnels API
  slug: modal-tunnels-api
- description: Multi-environment isolation (dev / staging / prod) within a workspace, each with its own apps, secrets, and quotas.
  name: Modal Environments API
  slug: modal-environments-api
- description: Manages workspaces, tokens, members, and authentication for the Modal control plane.
  name: Modal Token / Workspace API
  slug: modal-token-api
artifact_total: 35
collections:
- collection_type: open
  name: Modal Web Endpoints (Representative) Modal Web Endpoints (Representative) Modal Web Endpoints (Representative) Modal Web Endpoints (Representative) API
  slug: open-modal-labs-modal-web-endpoints-representative-api
- collection_type: open
  name: Modal Web Endpoints (Representative)
  slug: open-modal-labs
common:
- group: agent
  href: https://artifacts.apis.io/modal-labs/agentic-access/modal-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/modal-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/modal-labs/security/modal-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modal-labs-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/modal-labs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/modal-labs
- group: company
  title: ''
  type: Website
  url: https://modal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://modal.com/docs
- group: commercial
  href: https://artifacts.apis.io/modal-labs/plans/modal-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/modal-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/modal-labs/rate-limits/modal-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modal-labs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/modal-labs/finops/modal-labs-finops.yml
  title: ''
  type: FinOps
  url: finops/modal-labs-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://modal.com/blog/atom.xml
- group: other
  href: https://artifacts.apis.io/modal-labs/grpc/modal-labs-api.proto
  title: ''
  type: Protobuf
  url: grpc/modal-labs-api.proto
- group: build
  href: https://artifacts.apis.io/modal-labs/packages/modal-labs-packages.yml
  title: ''
  type: Packages
  url: packages/modal-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/modal-labs/packages/modal-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/modal-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/modal-labs/cli/modal-labs-cli.yml
  title: ''
  type: CLI
  url: cli/modal-labs-cli.yml
- group: agent
  href: https://artifacts.apis.io/modal-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/modal-labs/llms/modal-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modal-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/modal-labs/well-known/modal-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modal-labs-well-known.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://oidc.modal.com/.well-known/openid-configuration
- group: auth
  href: https://artifacts.apis.io/modal-labs/authentication/modal-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modal-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/modal-labs/conventions/modal-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modal-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/modal-labs/conventions/modal-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/modal-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/modal-labs/errors/modal-labs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modal-labs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/modal-labs/data-model/modal-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modal-labs-data-model.yml
- group: design
  href: https://artifacts.apis.io/modal-labs/conformance/modal-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modal-labs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/modal-labs/security/modal-labs-trust-center.yml
  title: ''
  type: Compliance
  url: security/modal-labs-trust-center.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.modal.com/
- group: auth
  href: https://artifacts.apis.io/modal-labs/security/modal-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/modal-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/modal-labs/security/modal-labs-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/modal-labs-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/modal-labs/lifecycle/modal-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modal-labs-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://modal.com/docs/guide/feature-maturity
- group: operate
  title: ''
  type: StatusPage
  url: https://status.modal.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://modal.com/docs/sdk/py/releases
- group: other
  href: https://artifacts.apis.io/modal-labs/overlays/modal-labs-modal-web-endpoints-representative-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/modal-labs-modal-web-endpoints-representative-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://modal.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://modal.com/docs/sdk/py/latest
- group: start
  title: ''
  type: GettingStarted
  url: https://modal.com/docs/examples/hello_world
- group: other
  title: ''
  type: Playground
  url: https://modal.com/playground
- group: commercial
  title: ''
  type: Pricing
  url: https://modal.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://modal.com/signup
- group: start
  title: ''
  type: Login
  url: https://modal.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://modal.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://modal.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://modal.com/slack
- group: commercial
  href: https://artifacts.apis.io/modal-labs/terms/modal-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/modal-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/modal-labs/privacy/modal-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modal-labs-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/modal-labs/deprecation/modal-labs-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/modal-labs-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/modal-labs/compliance/modal-labs-compliance.yml
  title: ''
  type: Attestations
  url: compliance/modal-labs-compliance.yml
- group: other
  href: https://artifacts.apis.io/modal-labs/eligibility/modal-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/modal-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/modal-labs/ai-preferences/modal-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/modal-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/modal-labs/data-license/modal-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/modal-labs-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/modal-labs/claude-managed-agents-modal-sandbox
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/modal-labs/modal-dojo
created: '2026-07-01'
description: Modal is a serverless cloud for AI, data, and general compute. Developers define infrastructure as code in Python (with JavaScript and Go SDKs) and run functions, GPUs, sandboxes, web endpoints, cron jobs, and volumes on demand. The primary developer interface is the Modal SDK and CLI communicating with a gRPC backend, not a conventional first-party REST API. User-deployed Modal Functions can be exposed as HTTPS web endpoints (@modal.fastapi_endpoint / asgi_app / wsgi_app / web_server) on *.modal.run, and Sandboxes can expose ports via network tunnels.
finops:
- has_sources: true
  method: derived
  name: Modal Finops
  primary_unit: workspace
  service_category: ''
  slug: modal-labs-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/modal-labs.png
layout: provider
modified: '2026-09-18'
name: Modal
nav: Providers
network: true
overview: 'Modal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Web Endpoints (Representative) API, and 21 more. Tagged areas include Serverless, Compute, GPU, AI Infrastructure, and Sandbox.


  The Modal catalog on APIs.io includes 1 Spectral governance ruleset.


  Modal''s developer surface includes documentation, engineering blog, CLI, authentication, changelog, API reference, getting-started guide, and 45 more developer resources.'
plans:
- name: Modal Plans Pricing
  plan_count: 9
  slug: modal-labs-plans-pricing
- name: Modal Price Estimates
  plan_count: 0
  slug: modal-labs-price-estimates
random_paper: 28
rate_limits:
- limit_count: 6
  name: Modal Rate Limits
  slug: modal-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Modal API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: modal-labs-rules
score:
  band: exemplar
  composite: 67.8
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
    base: 65.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.78
  coverage:
    artifact_dirs: 42
    catalog_earned: 54.5
    catalog_earned_first_party: 12.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 31.8
    contract_quality: 49.1
    developer_ergonomics: 84.9
    discoverability: 64.3
    operational_transparency: 59.5
  previous_composite: 67.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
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
screenshot: https://apis.io/screenshots/modal-labs/modal-labs-2026-10-11T111210.png
security:
- kind: authentication
  name: Modal Authentication
  slug: modal-labs-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Modal Domain Security
  slug: modal-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Modal Vulnerability Disclosure
  slug: modal-labs-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Modal Trust Center
  slug: modal-labs-trust-center
  summary_line: SOC 2 Type 2, HIPAA, PCI DSS
skill_count: 1
skills:
- name: modal
  slug: modal-labs-modal-skill
  url: https://artifacts.apis.io/modal-labs/skills/modal-labs-modal-skill.md
slug: modal-labs
tags:
- Serverless
- Compute
- GPU
- AI Infrastructure
- Sandbox
- Infrastructure as Code
website: https://modal.com/
---
