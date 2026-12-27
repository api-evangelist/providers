---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'MXNet provides APIs in Python, Scala, Java, C++, R, Julia, and Perl for deep learning model development, with the Gluon high-level API for imperative model building, Symbol/NDArray low-level APIs for '
  name: Apache MXNet
  slug: apache-mxnet
artifact_total: 26
common:
- group: commercial
  href: https://artifacts.apis.io/apache-mxnet/plans/apache-mxnet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-mxnet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-mxnet/rate-limits/apache-mxnet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-mxnet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-mxnet/finops/apache-mxnet-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-mxnet-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/mxnet/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/mxnet/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/mxnet/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/mxnet/blob/master/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/mxnet/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-mxnet/security/apache-mxnet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-mxnet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-mxnet/security/apache-mxnet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-mxnet-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apache-mxnet
- group: start
  title: ''
  type: Portal
  url: https://mxnet.apache.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/mxnet
- group: other
  title: ''
  type: Wiki
  url: https://cwiki.apache.org/confluence/display/MXNET/Apache+MXNet+Home
- group: operate
  title: ''
  type: IssueTracker
  url: https://issues.apache.org/jira/projects/MXNET/issues
- group: other
  title: ''
  type: MailingList
  url: mailto:dev@mxnet.apache.org
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: commercial
  href: https://artifacts.apis.io/apache-mxnet/data-license/apache-mxnet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-mxnet-data-license.yml
created: '2026-03-16'
description: Apache MXNet is a retired deep learning framework (now in the Apache Attic) designed for both efficiency and flexibility. It provided a multi-language API for building and training deep neural networks with support for distributed training, the Gluon high-level API, and deployment on edge devices. MXNet supported Python, Scala, Java, C++, R, Julia, and Perl.
features:
- description: Seamlessly transitions between Gluon eager imperative mode and symbolic execution for research flexibility and production efficiency.
  name: Hybrid Front-End
- description: Supports Parameter Server and Horovod for scalable distributed training across multiple GPUs and nodes.
  name: Distributed Training
- description: Native APIs in Python, Scala, Java, C++, R, Julia, Clojure, and Perl for broad developer accessibility.
  name: Multi-Language Bindings
- description: Intuitive Gluon API for imperative model building with automatic differentiation and dynamic computation graphs.
  name: Gluon High-Level API
- description: NumPy-like array operations for GPU-accelerated numerical computing as the foundation of MXNet computations.
  name: NDArray API
- description: Symbolic computation graph API for efficient inference and production deployment.
  name: Symbol API
- description: Pre-trained models for computer vision, NLP, and other tasks accessible via the Gluon model zoo.
  name: Model Zoo
- description: Lightweight deployment support for edge devices and mobile platforms via TVM and ONNX export.
  name: Edge Deployment
finops:
- has_sources: false
  method: generated
  name: Apache MXNet Finops
  primary_unit: request
  service_category: API
  slug: apache-mxnet-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-mxnet.png
integrations:
- description: Computer vision toolkit built on MXNet providing pre-trained models and training utilities for vision tasks.
  name: GluonCV
- description: NLP toolkit built on MXNet with pre-trained language models and text processing utilities.
  name: GluonNLP
- description: Time series modeling toolkit built on MXNet for probabilistic forecasting.
  name: GluonTS
- description: ONNX model format support for importing and exporting models to/from other frameworks.
  name: ONNX
- description: Apache TVM deep learning compiler for optimizing MXNet model deployment on diverse hardware targets.
  name: TVM
- description: Horovod distributed training framework integration for efficient multi-GPU and multi-node training.
  name: Horovod
- description: Dive into Deep Learning interactive textbook using MXNet for teaching deep learning concepts.
  name: D2L.ai
layout: provider
modified: '2026-04-19'
name: Apache MXNet
nav: Providers
network: true
overview: 'Apache MXNet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Deep Learning, Machine Learning, Neural Networks, and Python.


  Apache MXNet''s developer surface includes developer portal and 19 more developer resources.'
plans:
- name: Apache MXNet Plans Pricing
  plan_count: 3
  slug: apache-mxnet-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Apache MXNet Rate Limits
  slug: apache-mxnet-rate-limits
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    - against: base
      contribution: 5.38
      facet: open_source
      score: 75.0
      weight: 0.1
    base: 21.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 75.0
  previous_composite: 27.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-mxnet/apache-mxnet-2026-06-20T172124.png
security:
- kind: domain-security
  name: Apache MXNet Domain Security
  slug: apache-mxnet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache MXNet Vulnerability Disclosure
  slug: apache-mxnet-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-mxnet
tags:
- Artificial Intelligence
- Deep Learning
- Machine Learning
- Neural Networks
- Python
- Retired
use_cases:
- description: Build and train image classification, object detection, and segmentation models using GluonCV toolkit.
  name: Computer Vision
- description: Develop NLP models for text classification, sentiment analysis, and language modeling using GluonNLP.
  name: Natural Language Processing
- description: Build time series forecasting models using the GluonTS toolkit for probabilistic forecasting.
  name: Time Series Forecasting
- description: Train large neural networks across multiple GPUs and nodes using Parameter Server or Horovod.
  name: Distributed Deep Learning
- description: Rapid prototyping of novel deep learning architectures using the Gluon imperative API.
  name: Research Prototyping
website: https://www.apache.org/
---
